"""Reconcile frozen event, daily, weekly and grouped outputs independently."""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path

from .run import P, save, sha


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def validate(output):
    events = read(output / "events.csv")
    assert len({r["event_id"] for r in events}) == len(events), "Duplicate event ID"
    complete = [r for r in events if r["status"] == "complete"]
    counts = Counter((r["symbol"], r["reversal_pct"], "up" if r["direction"] == "1" else "down") for r in complete)
    for row in complete:
        assert int(row["start"]) < int(row["end"]) < int(row["confirm"])
        for h in P["release_horizons_minutes"]:
            if h >= int(row["duration_minutes"]):
                assert float(row[f"release_{h}m"]) == 1
                assert float(row[f"remaining_{h}m_pct"]) == 0
                assert row[f"active_{h}m"] == "False"
    group_keys = ("symbol", "reversal_pct", "direction", "amplitude_type", "amplitude_group")
    def key(row):
        return tuple(row[k] for k in group_keys)
    daily, weekly, duration = {}, {}, {}
    for filename, target in (("daily.csv", daily), ("weekly.csv", weekly), ("duration.csv", duration)):
        for row in read(output / filename):
            k = key(row)
            target[k] = target.get(k, 0) + int(row["count"])
    summary = read(output / "summary.csv")
    for row in summary:
        n = int(row["count"])
        assert daily[key(row)] == weekly[key(row)] == duration[key(row)] == n
        if row["amplitude_type"] == "all":
            assert counts[(row["symbol"], row["reversal_pct"], row["direction"])] == n
    for r in [v for v in summary if v["amplitude_type"] == "all"]:
        others = [v for v in summary if all(v[k] == r[k] for k in ("symbol", "reversal_pct", "direction"))
                  and v["amplitude_type"] == "exclusive"]
        assert sum(int(v["count"]) for v in others) == int(r["count"])
    for q in json.loads((output / "data_quality.json").read_text(encoding="utf-8")):
        assert q["rows"] == q["expected_rows"] == 129600
        assert sha(q["aggregate_path"]) == q["aggregate_sha256"]
    # Image presentation changes must not modify any tracked statistical CSV.
    visual = json.loads((output / "visualization_manifest.json").read_text(encoding="utf-8"))
    for name, expected in visual["statistics_sha256"].items():
        assert sha(output / name) == expected
    result = dict(status="pass", total_events=len(events), complete_events=len(complete),
                  censored_events=len(events)-len(complete), groups_reconciled=len(summary),
                  checks=["unique_event_ids", "endpoint_confirmation_order", "ended_release_100_remaining_0",
                          "event_daily_weekly_duration_totals", "exclusive_partition", "aggregate_hashes",
                          "presentation_did_not_change_statistics"])
    save(output / "VALIDATION.json", result)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    validate(a.output)
