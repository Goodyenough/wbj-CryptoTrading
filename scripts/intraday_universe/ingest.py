"""P1 offline/explicit-download qualification and archive audit."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess
from urllib.error import HTTPError

import numpy as np

from .data import (CONFIG, HERE, fetch, parse_funding, parse_prices, request_spec)


def save(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def fingerprint() -> dict:
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(HERE.iterdir()) if p.suffix in (".py", ".md", ".json")}


def qualify(cache: Path, output: Path, download=False) -> None:
    # Qualification is frozen before price-month archives are opened.
    output.mkdir(parents=True, exist_ok=True)
    save(output / "pre_qualification.json", dict(
        commit=subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
        source_sha256=fingerprint(), protocol=CONFIG,
        limitation="predeclared_seed_not_complete_historical_market"))

    def one(symbol):
        spec = request_spec(symbol, "klines", CONFIG["qualification_month"], "1d")
        try:
            payload, meta = fetch(spec, cache, download)
        except HTTPError as exc:
            if exc.code != 404:
                raise
            return dict(symbol=symbol, status="archive_missing_404"), None
        prices = parse_prices(payload, spec)
        median = float(np.median(prices[:, 6]))
        status = "eligible" if median >= CONFIG["median_daily_quote_minimum"] else "below_turnover_floor"
        return dict(symbol=symbol, status=status, median_daily_quote=median,
                    total_quote=float(prices[:, 6].sum()),
                    historical_contract_metadata="unknown", historical_spread_depth="unknown"), meta

    with ThreadPoolExecutor(max_workers=6) as pool:
        outcomes = list(pool.map(one, CONFIG["symbols"]))
    table = [row for row, _ in outcomes]
    eligible = sorted((r for r in table if r["status"] == "eligible"),
                      key=lambda r: (-r["total_quote"], r["symbol"]))
    selected = [r["symbol"] for r in eligible[:CONFIG["candidate_count"]]]
    save(output / "qualification.json", dict(rows=table, candidates=selected,
         sufficient=len(selected) >= CONFIG["minimum_candidates"],
         selection_source="2025-09_only_within_predeclared_seed",
         execution_qualified=False))
    save(output / "qualification_manifest.json", [m for _, m in outcomes if m is not None])
    print(f"Qualification: seeds={len(table)} eligible={len(eligible)} selected={len(selected)}", flush=True)
    if len(selected) < CONFIG["minimum_candidates"]:
        raise RuntimeError("Too few historical candidates; no replacement or threshold lowering")


def audit(cache: Path, output: Path, download=False) -> None:
    q = json.loads((output / "qualification.json").read_text(encoding="utf-8"))
    if not q["sufficient"]:
        raise ValueError("Qualification gate failed")
    save(output / "pre_price_audit.json", dict(source_sha256=fingerprint(), candidates=q["candidates"]))

    def one(symbol):
        metadata = []
        prices, funds = [], []
        for month in CONFIG["price_months"]:
            for kind, interval in (("klines", "1m"), ("fundingRate", "")):
                spec = request_spec(symbol, kind, month, interval)
                try:
                    payload, meta = fetch(spec, cache, download)
                    parsed = parse_prices(payload, spec) if kind == "klines" else parse_funding(payload, spec)
                except HTTPError as exc:
                    if exc.code != 404:
                        raise
                    return dict(symbol=symbol, status="missing_archive", file=spec["filename"]), metadata
                except ValueError as exc:
                    return dict(symbol=symbol, status="quality_failed", file=spec["filename"], reason=str(exc)), metadata
                metadata.append(meta)
                (prices if kind == "klines" else funds).append(parsed)
        a, f = np.concatenate(prices), np.concatenate(funds)
        if np.any(np.diff(a[:, 0]) != 60_000):
            return dict(symbol=symbol, status="quality_failed", reason="cross-month price gap"), metadata
        if np.any(np.diff(f[:, 3]) != f[1:, 1] * 3_600_000):
            return dict(symbol=symbol, status="quality_failed", reason="cross-month funding gap"), metadata
        print(f"Price audit: {symbol} rows={len(a)} pass", flush=True)
        return dict(symbol=symbol, status="price_research_pass", rows=len(a),
                    zero_volume_minutes=int((a[:, 5] == 0).sum()),
                    funding_events=len(f), execution_qualified=False,
                    spread_depth="unknown", funding_mark_proxy="trade_minute_open"), metadata

    with ThreadPoolExecutor(max_workers=4) as pool:
        outcomes = list(pool.map(one, q["candidates"]))
    rows = [r for r, _ in outcomes]
    save(output / "data_quality.json", dict(rows=rows,
         complete_pool=all(r["status"] == "price_research_pass" for r in rows),
         research_eligible=sum(r["status"] == "price_research_pass" for r in rows),
         execution_qualified=False))
    save(output / "price_manifest.json", [m for _, items in outcomes for m in items])
    print(f"Audit complete: {sum(r['status'] == 'price_research_pass' for r in rows)}/{len(rows)}", flush=True)


def load_coin(symbol: str, cache: Path):
    prices, funds = [], []
    for month in CONFIG["price_months"]:
        for kind, interval in (("klines", "1m"), ("fundingRate", "")):
            spec = request_spec(symbol, kind, month, interval)
            payload, _ = fetch(spec, cache, False)
            (prices if kind == "klines" else funds).append(
                parse_prices(payload, spec) if kind == "klines" else parse_funding(payload, spec))
    return np.concatenate(prices), np.concatenate(funds)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("phase", choices=["qualify", "audit"])
    p.add_argument("--cache", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--download", action="store_true")
    args = p.parse_args()
    (qualify if args.phase == "qualify" else audit)(args.cache, args.output, args.download)
