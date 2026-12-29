#!/usr/bin/env python3
"""Suture bench-test data processing.

仅供研究教学，不用于临床决策。
Research/education only, not for clinical decision-making.

Data nature: statistics and plots describe the input CSV exactly as
provided by the user; this tool makes no measurement of its own. The
--make-example file is synthetic demonstration data, not measurements.

Reads a CSV of bench measurements and prints per-group statistics,
optionally saving a plot. Expected columns:
  group,test_type,value,unit[,day]
test_type examples: straight_pull, knot_pull, degradation_mass_loss,
degradation_strength_retention (day column used for degradation series).

  python3 tools/test_data.py --make-example example.csv   # synthetic demo data
  python3 tools/test_data.py example.csv --plot out.png
  python3 tools/test_data.py --self-test
"""
import argparse, csv, os, random, statistics, sys
from collections import defaultdict

def make_example(path):
    """SYNTHETIC example data for demonstrating the tool - not measurements."""
    rng = random.Random(7)
    rows = []
    for group, mean in [("synthetic-A", 42.0), ("synthetic-B", 35.0)]:
        for _ in range(10):
            rows.append([group, "straight_pull", round(rng.gauss(mean, 3), 2), "N", ""])
            rows.append([group, "knot_pull", round(rng.gauss(mean * 0.72, 2.5), 2), "N", ""])
        for day in (0, 7, 14, 21, 28):
            for _ in range(3):
                ret = max(0.0, 100 - day * (2.2 if group.endswith("A") else 3.1) + rng.gauss(0, 2))
                rows.append([group, "degradation_strength_retention", round(ret, 1), "%", day])
    with open(path, "w", newline="", encoding="utf-8") as f:
        f.write("# SYNTHETIC EXAMPLE DATA - generated for tool demonstration; not measured\n")
        w = csv.writer(f)
        w.writerow(["group", "test_type", "value", "unit", "day"])
        w.writerows(rows)
    print(f"wrote synthetic example ({len(rows)} rows) to {path}")

DISCLAIMER = ("仅供研究教学，不用于临床决策。"
              " Research/education only, not for clinical decision-making.")

def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        raw = f.readlines()
    synthetic = any("SYNTHETIC" in ln.upper() for ln in raw if ln.startswith("#"))
    lines = [ln for ln in raw if not ln.startswith("#")]
    rows = list(csv.DictReader(lines))
    rows_synthetic = synthetic
    load.synthetic = rows_synthetic
    return rows

def summarise(rows):
    groups = defaultdict(list)
    for r in rows:
        key = (r["group"], r["test_type"], r.get("day") or "")
        groups[key].append(float(r["value"]))
    out = []
    for (g, t, d), vals in sorted(groups.items()):
        out.append((g, t, d, len(vals), statistics.mean(vals),
                    statistics.stdev(vals) if len(vals) > 1 else 0.0,
                    min(vals), max(vals)))
    return out

def plot(rows, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.sans-serif"] = ["Noto Sans CJK JP", "Noto Sans CJK SC", "DejaVu Sans",
                                       "Noto Sans CJK JP", "Noto Serif CJK SC"]
    series = defaultdict(list)
    for r in rows:
        if r["test_type"].startswith("degradation") and r.get("day"):
            series[r["group"]].append((int(r["day"]), float(r["value"])))
    if not series:
        print("no degradation series to plot")
        return
    for g, pts in sorted(series.items()):
        by_day = defaultdict(list)
        for d, v in pts:
            by_day[d].append(v)
        days = sorted(by_day)
        plt.errorbar(days, [statistics.mean(by_day[d]) for d in days],
                     yerr=[statistics.stdev(by_day[d]) if len(by_day[d]) > 1 else 0 for d in days],
                     marker="o", capsize=3, label=g)
    plt.xlabel("Day"); plt.ylabel("Strength retention (%)")
    plt.title("In-vitro degradation (input data as provided; "
              + ("SYNTHETIC example data, not measurements" if getattr(load, "synthetic", False)
                 else "data nature as provided by user, not verified by this tool") + ")")
    plt.figtext(0.01, 0.01, DISCLAIMER, fontsize=7, ha="left")
    plt.legend(); plt.grid(alpha=0.3); plt.tight_layout()
    plt.savefig(path, dpi=150)
    print(f"plot saved to {path}")

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv", nargs="?")
    p.add_argument("--make-example", metavar="PATH")
    p.add_argument("--plot", metavar="PATH")
    p.add_argument("--self-test", action="store_true")
    a = p.parse_args(argv)
    print(DISCLAIMER)
    if a.make_example:
        make_example(a.make_example); return 0
    if a.self_test:
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            ex = os.path.join(td, "ex.csv"); make_example(ex)
            rows = load(ex); stats = summarise(rows)
            assert len(rows) == 70 and stats
            png = os.path.join(td, "out.png"); plot(rows, png)
            assert os.path.getsize(png) > 0
        print("self-test OK: synthetic example generated, summarised and plotted")
        return 0
    if not a.csv:
        p.error("give a CSV path, --make-example, or --self-test")
    rows = load(a.csv)
    print("Data nature: " + ("SYNTHETIC example data, not measurements."
          if getattr(load, "synthetic", False) else
          "input data as provided by user; not measured or verified by this tool."))
    print(f"{'group':<16}{'test_type':<34}{'day':<5}{'n':<4}{'mean':>9}{'sd':>8}{'min':>9}{'max':>9}")
    for g, t, d, n, mean, sd, lo, hi in summarise(rows):
        print(f"{g:<16}{t:<34}{d:<5}{n:<4}{mean:>9.2f}{sd:>8.2f}{lo:>9.2f}{hi:>9.2f}")
    if a.plot:
        plot(rows, a.plot)
    return 0

if __name__ == "__main__":
    sys.exit(main())
