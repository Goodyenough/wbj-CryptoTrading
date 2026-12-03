"""One DC event list feeds all market-motion measurements."""
from __future__ import annotations

import numpy as np


def identify(close, threshold):
    """Close-price extrema, separate reversal confirmation, explicit edge censoring."""
    x = np.asarray(close, dtype=float)
    if x.ndim != 1 or not len(x) or not np.isfinite(x).all() or np.any(x <= 0):
        raise ValueError("Expected a nonempty finite positive close sequence")
    if not 0 < threshold < 1:
        raise ValueError("Invalid reversal threshold")
    events = []
    direction = 0
    low = high = 0
    start = extreme = 0
    first = True
    for i, p in enumerate(x):
        if direction == 0:
            if p < x[low]:
                low = i
            if p > x[high]:
                high = i
            if p >= x[low] * (1 + threshold):
                direction, start, extreme = 1, low, i
            elif p <= x[high] * (1 - threshold):
                direction, start, extreme = -1, high, i
            continue
        if (direction == 1 and p > x[extreme]) or (direction == -1 and p < x[extreme]):
            extreme = i
        reversed_now = (direction == 1 and p <= x[extreme] * (1 - threshold)
                        or direction == -1 and p >= x[extreme] * (1 + threshold))
        if reversed_now:
            events.append(dict(start=start, end=extreme, confirm=i, direction=direction,
                               status="left_censored" if first else "complete"))
            first = False
            start, extreme, direction = extreme, i, -direction
    if direction == 0:
        events.append(dict(start=0, end=len(x) - 1, confirm=None, direction=0,
                           status="both_censored"))
    else:
        events.append(dict(start=start, end=extreme, confirm=None, direction=direction,
                           status="both_censored" if first else "right_censored"))
    return events


def efficiency(close, horizon):
    x = np.asarray(close, dtype=float)
    if type(horizon) is not int or horizon < 1:
        raise ValueError("Positive whole-minute horizon required")
    if len(x) <= horizon:
        return np.array([])
    cumulative = np.r_[0., np.cumsum(np.abs(np.diff(x)))]
    distance = cumulative[horizon:] - cumulative[:-horizon]
    return np.divide(np.abs(x[horizon:] - x[:-horizon]), distance,
                     out=np.zeros_like(distance), where=distance > 0)


def release(close, event, minutes):
    if minutes < 0:
        raise ValueError("Negative horizon")
    s, e = event["start"], event["end"]
    if e <= s or close[e] == close[s]:
        raise ValueError("No directional span")
    if s + minutes >= e:
        return dict(released=1., remaining_pct=0., active=False)
    p = close[s + minutes]
    return dict(released=float((p - close[s]) / (close[e] - close[s])),
                remaining_pct=float(event["direction"] * (close[e] / p - 1) * 100),
                active=True)


def event_metrics(close, event, horizons, fractions):
    s, e, d = event["start"], event["end"], event["direction"]
    path = np.asarray(close[s:e + 1], dtype=float)
    delta = np.diff(path)
    denominator = float(np.abs(delta).sum())
    drawdown = ((1 - path / np.maximum.accumulate(path)) if d == 1
                else (path / np.minimum.accumulate(path) - 1)) if d else np.zeros(len(path))
    nonzero = delta[delta != 0]
    adverse = nonzero * d < 0
    runs = int((adverse & np.r_[True, ~adverse[:-1]]).sum()) if len(adverse) else 0
    out = dict(amplitude_pct=float(d * (path[-1] / path[0] - 1) * 100),
               duration_minutes=e - s,
               confirmation_delay_minutes=None if event["confirm"] is None else event["confirm"] - e,
               max_adverse_pct=float(drawdown.max() * 100),
               adverse_p50_pct=float(np.median(drawdown) * 100),
               adverse_p90_pct=float(np.quantile(drawdown, .9) * 100),
               path_efficiency=abs(float(path[-1] - path[0])) / denominator if denominator else 0.,
               adverse_runs=runs)
    if e > s and path[-1] != path[0]:
        progress = (path - path[0]) / (path[-1] - path[0])
        for f in fractions:
            out[f"first_{int(f * 100)}pct_minutes"] = int(np.flatnonzero(progress >= f)[0])
        for h in horizons:
            out[f"release_{h}m"] = release(close, event, h)["released"]
            out[f"remaining_{h}m_pct"] = release(close, event, h)["remaining_pct"]
            out[f"active_{h}m"] = release(close, event, h)["active"]
    return out


def quantiles(values):
    a = np.asarray(values, dtype=float)
    if not len(a):
        return dict(n=0, mean=None, p25=None, p50=None, p75=None, p90=None)
    if not np.isfinite(a).all():
        raise ValueError("Nonfinite statistic")
    return dict(n=len(a), mean=float(a.mean()),
                **{f"p{p}": float(np.quantile(a, p / 100)) for p in (25, 50, 75, 90)})


def daily_counts(events, total_days=90):
    counts = np.zeros(total_days, dtype=int)
    for ev in events:
        day = ev["end"] // 1440
        if not 0 <= day < total_days:
            raise ValueError("Event outside observed days")
        counts[day] += 1
    return counts


def longest_zero_days(counts):
    best = current = 0
    for n in counts:
        current = current + 1 if n == 0 else 0
        best = max(best, current)
    return best


def describe(events, total_minutes=129600):
    """Descriptive summary, never a trade/return expectation."""
    total_days = total_minutes // 1440
    counts = daily_counts(events, total_days)
    durations = [r["duration_minutes"] for r in events]
    amplitudes = np.array([r["amplitude_pct"] for r in events])
    short = np.array(durations) <= 480
    endpoints = sorted(r["end"] for r in events)
    gaps = np.diff([0, *endpoints, total_minutes - 1])
    return dict(count=len(events), per_day=len(events) / total_days,
                median_daily=float(np.median(counts)), active_day_fraction=float((counts > 0).mean()),
                longest_zero_days=longest_zero_days(counts),
                longest_observed_gap_minutes=int(gaps.max()),
                top3_days_count_share=float(np.sort(counts)[-3:].sum() / len(events)) if events else None,
                duration=quantiles(durations), amplitude=quantiles(amplitudes),
                under4h_fraction=float((np.array(durations) <= 240).mean()) if events else None,
                under8h_fraction=float(short.mean()) if events else None,
                amplitude_weighted_under8h=float(amplitudes[short].sum() / amplitudes.sum()) if events else None,
                max_adverse=quantiles([r["max_adverse_pct"] for r in events]),
                path_efficiency=quantiles([r["path_efficiency"] for r in events]),
                first25=quantiles([r["first_25pct_minutes"] for r in events]),
                first50=quantiles([r["first_50pct_minutes"] for r in events]),
                first75=quantiles([r["first_75pct_minutes"] for r in events]),
                first90=quantiles([r["first_90pct_minutes"] for r in events]))


def aggregate_minutes(a, minutes):
    """Strict contiguous-minute input, UTC aligned, all requested descriptive scales."""
    if minutes not in (3, 5, 15, 30, 60, 240):
        raise ValueError("Unsupported scale")
    if len(a) and (np.any(np.diff(a[:, 0]) != 60_000) or np.any(a[:, 0] % 60_000)):
        raise ValueError("Missing/unordered minutes")
    if not len(a):
        return np.empty((0, 7))
    start = (-int(a[0, 0] // 60_000)) % minutes
    n = (len(a) - start) // minutes
    if n <= 0:
        return np.empty((0, 7))
    b = a[start:start + n * minutes].reshape(n, minutes, 7)
    return np.column_stack([b[:, 0, 0], b[:, 0, 1], b[:, :, 2].max(1), b[:, :, 3].min(1),
                            b[:, -1, 4], b[:, :, 5].sum(1), b[:, :, 6].sum(1)])


def audit_events(close, threshold, events):
    """Independent extrema and first-crossing checks over each recorded interval."""
    failures = []
    for j, ev in enumerate(events):
        s, e, k, d = (ev[name] for name in ("start", "end", "confirm", "direction"))
        if ev["status"] != "complete":
            continue
        if not 0 <= s < e < k < len(close):
            failures.append([j, "invalid_time_order"])
            continue
        segment = close[s:k + 1]
        arg = int(np.argmax(segment) if d == 1 else np.argmin(segment))
        if s + arg != e:
            failures.append([j, "not_extreme_or_not_first_equal"])
        track = np.maximum.accumulate(segment) if d == 1 else np.minimum.accumulate(segment)
        crosses = segment <= track * (1 - threshold) if d == 1 else segment >= track * (1 + threshold)
        # The previous leg confirms after start: reversal of this leg can only
        # be tested once this leg's own direction was confirmed.
        previous_confirmation = events[j - 1]["confirm"]
        valid = np.flatnonzero(crosses & (np.arange(len(segment)) + s >= previous_confirmation))
        if not len(valid) or s + int(valid[0]) != k:
            failures.append([j, "not_first_reversal_confirmation"])
        if events[j - 1]["end"] != s or events[j - 1]["direction"] != -d:
            failures.append([j, "broken_adjacency"])
    return failures
