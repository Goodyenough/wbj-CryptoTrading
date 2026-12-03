"""Presentation-only rerender from frozen events; no statistics are changed."""
import argparse
import csv
from pathlib import Path
import shutil

from .run import P, load, plot_coin, save, sha, state


def render(cache, output):
    tracked = ["events.csv", "summary.csv", "summary.json", "release.csv", "daily.csv", "blocks.csv"]
    before = {name: sha(output / name) for name in tracked}
    with (output / "events.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    old = output / "charts_initial"
    old.mkdir(exist_ok=True)
    for symbol in P["symbols"]:
        name = symbol + "_overview.png"
        if not (old / name).exists():
            shutil.copy2(output / "charts" / name, old / name)
        groups = {}
        for q in P["reversal_thresholds"]:
            selected = []
            for r in rows:
                if r["symbol"] != symbol or r["status"] != "complete" or float(r["reversal_pct"]) != q * 100:
                    continue
                item = dict(r)
                for key in ("start", "end", "confirm", "direction", "duration_minutes"):
                    item[key] = int(r[key])
                for key in ["amplitude_pct", "max_adverse_pct", *[f"release_{h}m" for h in P["release_horizons_minutes"]]]:
                    item[key] = float(r[key])
                selected.append(item)
            groups[q] = selected
        a, _ = load(symbol, cache, False)
        plot_coin(symbol, a, groups, output)
    after = {name: sha(output / name) for name in tracked}
    if before != after:
        raise RuntimeError("Presentation-only render changed statistics")
    save(output / "visualization_manifest.json", dict(**state(), statistics_sha256=after,
         change="exclusive categorical chart bins only; full tails retained; initial images preserved"))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    render(a.cache, a.output)
