#!/usr/bin/env python3
"""Generate docs/assets/tensile-retention.svg from data/tensile-curves.csv.

仅供研究教学，不用于临床决策。
Research/education only, not for clinical decision-making.

Data nature: every plotted point is a manufacturer-stated tensile-strength
retention value transcribed from the catalogue / IFU / product guide cited
in that row's `source` field in data/tensile-curves.csv. These are
manufacturer declarations, not measurements made by this project and not
literature-extracted experimental data. Some points are the lower bound of
a manufacturer-stated range (noted in the brand field). Lines between
points are straight visual connectors only: they are not fitted curves and
values between stated days must not be read off as data.
"""
import csv, os
from collections import defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

DISCLAIMER = ("仅供研究教学，不用于临床决策。"
              " Research/education only, not for clinical decision-making.")
DATA_NATURE = ("Data nature: manufacturer-stated retention points "
               "(catalogue/IFU/product guide per row source); "
               "not project measurements; connecting lines are visual "
               "connectors only, not fitted curves.")

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
series = defaultdict(list)
with open(os.path.join(ROOT, "data/tensile-curves.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(f):
        # Group by brand AND size range: different USP size ranges of the
        # same brand have different stated retention and must not merge.
        series[f"{r['brand']} ({r['usp_size']})"].append(
            (float(r["day"]), float(r["retention_pct"])))
plt.rcParams["svg.fonttype"] = "none"  # keep labels/disclaimer as SVG text
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Noto Sans CJK JP", "Noto Sans CJK SC", "DejaVu Sans",
                                   "Noto Sans CJK JP", "Noto Serif CJK SC"]
plt.figure(figsize=(9, 5.6))
for label, pts in sorted(series.items()):
    pts.sort()
    plt.plot([p[0] for p in pts], [p[1] for p in pts], marker="o", ms=3, label=label)
plt.xlabel("Days after implantation")
plt.ylabel("Tensile-strength retention (%)")
plt.title("Manufacturer-stated tensile-strength retention\n"
          "(see data/tensile-curves.csv for per-row sources)", fontsize=10)
plt.figtext(0.01, 0.01, DISCLAIMER + "\n" + DATA_NATURE, fontsize=6.5, ha="left")
plt.grid(alpha=0.3); plt.legend(fontsize=6, ncol=2)
plt.tight_layout(rect=(0, 0.07, 1, 1))
out = os.path.join(ROOT, "docs/assets/tensile-retention.svg")
os.makedirs(os.path.dirname(out), exist_ok=True)
plt.savefig(out, format="svg")
print(DISCLAIMER)
print(DATA_NATURE)
print(f"wrote {out} with {len(series)} series")
