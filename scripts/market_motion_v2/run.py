"""Run user V2 M1-M4 only. No trading signals, backtests, ranking, or portfolio."""
from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess

import numpy as np

from intraday_universe.data import fetch, parse_prices, request_spec, timestamp
from .core import (aggregate_minutes, audit_events, daily_counts, describe,
                   efficiency, event_metrics, identify, quantiles)

HERE = Path(__file__).parent
P = json.loads((HERE / "parameters.json").read_text(encoding="utf-8"))
DIRECTIONS = {1: "up", -1: "down"}
START, END = timestamp(P["start"]), timestamp(P["end"])
DAYS = (END - START) // 86_400_000
MONTHS = ("2025-10", "2025-11", "2025-12")


def save(path, obj):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def csv_write(path, rows):
    rows = list(rows)
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with Path(path).open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def iso(t):
    return datetime.fromtimestamp(t / 1000, timezone.utc).isoformat(timespec="milliseconds")


def state():
    return dict(git_commit=subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
                utc=datetime.now(timezone.utc).isoformat(), python=platform.python_version(),
                numpy=np.__version__, parameters=P,
                source_sha256={str(p.relative_to(HERE)): sha(p) for p in sorted(HERE.iterdir())
                               if p.suffix in (".py", ".json", ".md")},
                shared_reader_sha256=sha(HERE.parent / "intraday_universe/data.py"))


def load(symbol, cache, download=False):
    if symbol not in P["symbols"]:
        raise ValueError("V2 permits only four symbols")
    all_rows, manifest = [], []
    for month in MONTHS:
        spec = request_spec(symbol, "klines", month, "1m")
        payload, meta = fetch(spec, cache, download)
        all_rows.append(parse_prices(payload, spec))
        manifest.append(meta)
    a = np.concatenate(all_rows)
    a = a[(a[:, 0] >= START) & (a[:, 0] < END)]
    if (len(a) != DAYS * 1440 or a[0, 0] != START or a[-1, 0] != END - 60_000
            or np.any(np.diff(a[:, 0]) != 60_000)):
        raise ValueError("Incomplete 90-day observed window")
    return a, manifest


def prepare(cache, output, aggregate_cache, download):
    output.mkdir(parents=True, exist_ok=True)
    aggregate_cache.mkdir(parents=True, exist_ok=True)
    save(output / "pre_data_manifest.json", state())
    quality, manifest = [], []
    for symbol in P["symbols"]:
        a, m = load(symbol, cache, download)
        manifest.extend(m)
        row = dict(symbol=symbol, start=iso(a[0, 0]), last_close=iso(a[-1, 0] + 59_999),
                   rows=len(a), expected_rows=DAYS * 1440, missing=0, duplicates=0,
                   invalid_ohlc=0, nonfinite=0, zero_volume_minutes=int((a[:, 5] == 0).sum()),
                   returns_over20pct=int((np.abs(np.diff(a[:, 4]) / a[:-1, 4]) > .2).sum()),
                   historical_contract_metadata="unknown", historical_spread_depth="unknown",
                   imputed=False, status="minute_price_data_pass")
        aggregates = {f"m{n}": aggregate_minutes(a, n) for n in P["aggregate_minutes"]}
        path = aggregate_cache / f"{symbol}_aggregates.npz"
        np.savez_compressed(path, **aggregates)
        row["aggregate_path"] = str(path.resolve())
        row["aggregate_sha256"] = sha(path)
        row["aggregate_counts"] = {key: len(value) for key, value in aggregates.items()}
        quality.append(row)
        print(f"M1 {symbol}: {len(a)} minutes, aggregates complete", flush=True)
    save(output / "data_quality.json", quality)
    save(output / "input_manifest.json", manifest)
    shutil.copy2(HERE / "parameters.json", output / "parameters.json")
    shutil.copy2(HERE / "MEASUREMENT.md", output / "MEASUREMENT.md")


def period_groups(events):
    eps = 1e-10
    for direction, name in DIRECTIONS.items():
        selected = [e for e in events if e["direction"] == direction]
        yield dict(direction=name, amplitude_type="all", amplitude_group="all"), selected
        for bound in P["amplitude_thresholds_pct"]:
            yield dict(direction=name, amplitude_type="cumulative", amplitude_group=f">={bound:g}%"), [
                e for e in selected if e["amplitude_pct"] + eps >= bound]
        limits = [0, .5, 1, 2, 3, 5, float("inf")]
        for low, high in zip(limits, limits[1:]):
            label = f"[{low:g},{high:g})%" if np.isfinite(high) else ">=5%"
            yield dict(direction=name, amplitude_type="exclusive", amplitude_group=label), [
                e for e in selected if e["amplitude_pct"] + eps >= low and e["amplitude_pct"] + eps < high]


def flatten_summary(metadata, summary):
    out = dict(metadata)
    for key, value in summary.items():
        if isinstance(value, dict):
            out.update({f"{key}_{k}": v for k, v in value.items()})
        else:
            out[key] = value
    return out


def analyze_coin(symbol, a):
    close = a[:, 4]
    events, summaries, daily, weekly, duration, releases, stress, fixed = [], [], [], [], [], [], [], []
    month_blocks = []
    day_prices = close.reshape(DAYS, 1440)
    ranges = (day_prices.max(1) / day_prices.min(1) - 1) * 100
    # Deterministic stable tie handling; largest three daily close ranges.
    extreme_days = sorted(range(DAYS), key=lambda d: (-ranges[d], d))[:P["extreme_days_removed"]]
    audits = []
    all_by_threshold = {}
    for q in P["reversal_thresholds"]:
        raw = identify(close, q)
        failures = audit_events(close, q, raw)
        if failures:
            raise ValueError(f"Independent event audit failed {symbol}: {failures[:5]}")
        measured = []
        for j, e in enumerate(raw):
            row = dict(symbol=symbol, reversal_pct=q * 100, event_id=f"{symbol}_q{q:g}_{j:05d}", **e)
            row.update(event_metrics(close, e, P["release_horizons_minutes"], P["release_fractions"]))
            row.update(start_time=iso(a[e["start"], 0] + 59_999),
                       end_time=iso(a[e["end"], 0] + 59_999),
                       confirmation_time=None if e["confirm"] is None else iso(a[e["confirm"], 0] + 59_999),
                       start_price=float(close[e["start"]]), end_price=float(close[e["end"]]),
                       confirmation_price=None if e["confirm"] is None else float(close[e["confirm"]]),
                       adverse_to_threshold=row["max_adverse_pct"] / (q * 100),
                       overlaps_extreme_day=any(e["start"] // 1440 <= d <= e["end"] // 1440 for d in extreme_days))
            events.append(row)
            if e["status"] == "complete":
                measured.append(row)
        all_by_threshold[q] = measured
        audits.append(dict(symbol=symbol, reversal_pct=q * 100, total=len(raw), complete=len(measured),
                           censored=len(raw) - len(measured), independent_assertion_failures=0))
        for meta, group in period_groups(measured):
            meta = dict(symbol=symbol, reversal_pct=q * 100, **meta)
            summaries.append(flatten_summary(meta, describe(group)))
            counts = daily_counts(group)
            for day, n in enumerate(counts):
                date = datetime.fromtimestamp((START + day * 86_400_000) / 1000, timezone.utc)
                daily.append(dict(**meta, date=date.strftime("%Y-%m-%d"), day=day,
                                  iso_week=date.strftime("%G-W%V"), count=int(n)))
            weeks = {}
            for day, n in enumerate(counts):
                date = datetime.fromtimestamp((START + day * 86_400_000) / 1000, timezone.utc)
                key = date.strftime("%G-W%V")
                weeks.setdefault(key, []).append(int(n))
            for key, items in weeks.items():
                weekly.append(dict(**meta, week=key, observed_days=len(items),
                                   partial_week=len(items) < 7, count=sum(items), per_observed_day=sum(items) / len(items)))
            cutoffs = P["duration_boundaries_minutes"]
            bins = np.searchsorted(cutoffs, [e["duration_minutes"] for e in group], side="left")
            for i in range(len(cutoffs) + 1):
                duration.append(dict(**meta, duration_bin=i + 1,
                    lower_exclusive_minutes=0 if i == 0 else cutoffs[i - 1],
                    upper_inclusive_minutes=cutoffs[i] if i < len(cutoffs) else None,
                    count=int((bins == i).sum()), proportion=float((bins == i).mean()) if len(bins) else None))
            for h in P["release_horizons_minutes"]:
                active = [e for e in group if e[f"active_{h}m"]]
                for scope, items in (("all", group), ("still_active", active)):
                    releases.append(dict(**meta, horizon_minutes=h, scope=scope,
                        denominator=len(items), parent_denominator=len(group),
                        still_active_fraction=len(active) / len(group) if group else None,
                        **{f"release_{k}": v for k, v in quantiles([e[f"release_{h}m"] for e in items]).items()},
                        **{f"remaining_{k}": v for k, v in quantiles([e[f"remaining_{h}m_pct"] for e in items]).items()}))
            trimmed = [e for e in group if not e["overlaps_extreme_day"]]
            stress.append(dict(**meta, removed_day_indices=extreme_days, retained_events=len(trimmed),
                               events_per_retained_day=len(trimmed) / (DAYS - len(extreme_days)),
                               original_events_per_day=len(group) / DAYS,
                               duration_p50=quantiles([e["duration_minutes"] for e in trimmed])["p50"],
                               efficiency_p50=quantiles([e["path_efficiency"] for e in trimmed])["p50"],
                               under8h=float(np.mean([e["duration_minutes"] <= 480 for e in trimmed])) if trimmed else None))
            for block in range(3):
                items = [e for e in group if e["end"] // (30 * 1440) == block]
                month_blocks.append(dict(**meta, block=block + 1, events_per_day=len(items) / 30,
                        count=len(items), duration_p50=quantiles([e["duration_minutes"] for e in items])["p50"],
                        efficiency_p50=quantiles([e["path_efficiency"] for e in items])["p50"],
                        under8h=float(np.mean([e["duration_minutes"] <= 480 for e in items])) if items else None))
    for h in P["efficiency_horizons_minutes"]:
        values = efficiency(close, h)
        fixed.append(dict(symbol=symbol, horizon_minutes=h, **quantiles(values)))
    return dict(events=events, summary=summaries, daily=daily, weekly=weekly, duration=duration,
                release=releases, trimmed=stress, blocks=month_blocks, fixed_efficiency=fixed,
                audit=audits, extreme_days=extreme_days), all_by_threshold


def plot_coin(symbol, a, groups, output):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    x = a[:, 4]
    main = groups[P["primary_threshold"]]
    chart = output / "charts"
    chart.mkdir(exist_ok=True)
    fig, axes = plt.subplots(3, 2, figsize=(12, 12), constrained_layout=True)
    for d, label, color in [(1, "up", "#2463a6"), (-1, "down", "#b54b38")]:
        es = [e for e in main if e["direction"] == d]
        offset = -.18 if d == 1 else .18
        # Category bins retain the full tail without squeezing all typical
        # observations into the leftmost pixels of a 0..100% / 0..96h axis.
        amp_bins = np.histogram([e["amplitude_pct"] for e in es], bins=[0, .5, 1, 2, 3, 5, np.inf])[0]
        time_bins = np.bincount(np.searchsorted(P["duration_boundaries_minutes"],
            [e["duration_minutes"] for e in es], side="left"), minlength=9)
        axes[0, 0].bar(np.arange(6) + offset, amp_bins, .36, label=label, color=color)
        axes[0, 1].bar(np.arange(9) + offset, time_bins, .36, label=label, color=color)
        axes[1, 0].scatter([e["duration_minutes"] / 60 for e in es], [e["amplitude_pct"] for e in es],
                           s=6, alpha=.35, label=label, color=color)
        axes[1, 1].hist([e["max_adverse_pct"] for e in es], bins=np.linspace(0, .5, 31),
                        histtype="step", label=label, color=color)
        selected = [e for e in es if e["amplitude_pct"] + 1e-10 >= 1]
        axes[2, 0].plot(range(DAYS), daily_counts(selected), lw=.7, label=label + " >=1%", color=color)
        if selected:
            axes[2, 1].plot(P["release_horizons_minutes"],
                [np.median([e[f"release_{h}m"] for e in selected]) * 100 for h in P["release_horizons_minutes"]],
                marker="o", label=label + " >=1%", color=color)
    axes[0, 0].set_xticks(range(6), ["<0.5", "0.5-1", "1-2", "2-3", "3-5", ">=5"])
    axes[0, 1].set_xticks(range(9), ["<=15m", "15-30m", "30-60m", "1-2h", "2-4h", "4-8h", "8-12h", "12-24h", ">24h"], rotation=30)
    labels = [("Amplitude distribution (exclusive groups)", "Wave amplitude (%)", "Waves"),
              ("Duration distribution (exclusive groups)", "Duration", "Waves"),
              ("Amplitude vs duration", "Hours", "Amplitude (%)"),
              ("Internal adverse move (threshold constrained)", "Maximum adverse (%)", "Waves"),
              ("Daily >=1% waves; zeros retained", "UTC day index", "Waves"),
              ("Median released; ended waves = 100%", "Minutes after retrospective start", "Released (%)")]
    for ax, (title, xlabel, ylabel) in zip(axes.flat, labels):
        ax.set(title=title, xlabel=xlabel, ylabel=ylabel)
        ax.legend(fontsize=8)
        ax.grid(alpha=.2)
    fig.suptitle(f"{symbol}: q=0.5%; complete close-price waves; Oct 3-Dec 31 2025 UTC")
    fig.savefig(chart / f"{symbol}_overview.png", dpi=140)
    plt.close(fig)
    chosen = sorted(set([0, len(main) // 2, len(main) - 1,
                         max(range(len(main)), key=lambda i: main[i]["duration_minutes"]),
                         max(range(len(main)), key=lambda i: main[i]["amplitude_pct"])]))
    fig, axes = plt.subplots(len(chosen), 1, figsize=(12, 3.4 * len(chosen)), constrained_layout=True, squeeze=False)
    samples = []
    for ax, j in zip(axes[:, 0], chosen):
        e = main[j]
        s, end, c = e["start"], e["end"], e["confirm"]
        pad = min(120, max(10, (c - s) // 10))
        left, right = max(0, s - pad), min(len(x), c + pad + 1)
        indices = np.arange(left, right)
        ax.plot((indices - s) / 60, x[left:right], lw=.8, color="#394d64")
        for k, label, color in [(s, "start extreme", "#2463a6"), (end, "end extreme", "#b54b38"),
                                (c, "reversal confirmation", "#198754")]:
            ax.scatter((k - s) / 60, x[k], color=color, label=label, zorder=3)
            ax.axvline((k - s) / 60, color=color, alpha=.3)
        boundary = x[end] * (1 - e["direction"] * P["primary_threshold"])
        ax.axhline(boundary, ls="--", color="#198754", alpha=.7, label="reversal boundary")
        ax.set(title=f"{e['event_id']} | {e['start_time']} | duration {end-s}m; confirmation +{c-end}m",
               xlabel="Hours relative to retrospective start (not a real-time entry)", ylabel="Close price")
        ax.legend(fontsize=8, loc="best")
        ax.grid(alpha=.2)
        samples.append(dict(symbol=symbol, event_id=e["event_id"], start=s, end=end, confirm=c,
                            direction=e["direction"], start_price=x[s], end_price=x[end], confirm_price=x[c],
                            reversal_boundary=boundary, selection="first/middle/last/longest/largest, deduplicated",
                            human_visual_review="pending"))
    fig.savefig(chart / f"{symbol}_samples.png", dpi=130)
    plt.close(fig)
    return samples


def fmt(value, digits=2):
    return "—" if value is None else f"{value:.{digits}f}"


def coin_report(symbol, result, output):
    main = [r for r in result["summary"] if r["reversal_pct"] == .5 and r["amplitude_type"] == "cumulative"]
    lines = [f"# {symbol} 市场运动规律（V2第一阶段）", "",
             "仅描述2025-10-03至12-31 UTC、1m收盘价波段；不含交易信号、策略收益或周期适配结论。",
             "主反转阈值0.5%；首尾不完整波段不进入下表。幅度越大，样本越少。", "",
             "|方向|累计幅度|波段数|日均|持续中位(min)|P90(min)|≤8h次数占比|≤8h幅度权重|路径效率中位|最长零波段日|",
             "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r in main:
        lines.append(f"|{r['direction']}|{r['amplitude_group']}|{r['count']}|{fmt(r['per_day'])}|{fmt(r['duration_p50'])}|{fmt(r['duration_p90'])}|{fmt(None if r['under8h_fraction'] is None else r['under8h_fraction']*100)}%|{fmt(None if r['amplitude_weighted_under8h'] is None else r['amplitude_weighted_under8h']*100)}%|{fmt(r['path_efficiency_p50'],3)}|{r['longest_zero_days']}|")
    lines.extend(["", f"![波段画像](charts/{symbol}_overview.png)", "", f"![确定性抽样](charts/{symbol}_samples.png)", "",
                  "完整累计/互斥组、逐日/周、持续时间分组、释放与仍存续条件分母，见同目录CSV（按symbol筛选）。",
                  "内部反向回撤受0.5%切段阈值约束，不代表真实止损存活；固定15/60/240分钟效率见fixed_efficiency.csv。",
                  "幅度释放可以回退；实际终点后固定100%，剩余0，不读取下一波段。首尾删失、历史数据使用史及90天状态局限均保留。",
                  "R04及R07–R10未开展；没有选定交易周期或持仓规则。"])
    (output / f"{symbol}_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def analyze(cache, output):
    expected = json.loads((output / "input_manifest.json").read_text(encoding="utf-8"))
    save(output / "pre_analysis_manifest.json", state())
    combined = {}
    samples = []
    for symbol in P["symbols"]:
        a, meta = load(symbol, cache, False)
        if meta != [m for m in expected if m["symbol"] == symbol]:
            raise ValueError("Input hash changed since M1")
        result, groups = analyze_coin(symbol, a)
        samples.extend(plot_coin(symbol, a, groups, output))
        coin_report(symbol, result, output)
        for key, value in result.items():
            if key == "extreme_days":
                continue
            combined.setdefault(key, []).extend(value)
        save(output / f"{symbol}_extreme_days.json", dict(indices=result["extreme_days"],
             dates=[iso(START + d * 86_400_000)[:10] for d in result["extreme_days"]]))
        print(f"M2/M3 {symbol}: complete waves per q " + str({q: len(es) for q, es in groups.items()}), flush=True)
    for key, rows in combined.items():
        csv_write(output / f"{key}.csv", rows)
    csv_write(output / "visual_samples.csv", samples)
    save(output / "summary.json", dict(summary=combined["summary"],
         fixed_efficiency=combined["fixed_efficiency"], audit=combined["audit"]))
    save(output / "completed_manifest.json", state())
    print("M3 outputs complete. Visual review and M4 synthesis remain; no later stages launched.", flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("phase", choices=["prepare", "analyze"])
    p.add_argument("--cache", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--aggregate-cache", type=Path, default=Path("data/market_motion_v2_aggregates"))
    p.add_argument("--download", action="store_true")
    args = p.parse_args()
    if args.phase == "prepare":
        prepare(args.cache, args.output, args.aggregate_cache, args.download)
    else:
        if args.download:
            p.error("Analysis is offline only")
        analyze(args.cache, args.output)
