#!/usr/bin/env python3
"""Generate docs/assets/tensile-retention.svg from data/tensile-curves.csv.
Only manufacturer-stated points already in the dataset are plotted."""
import csv, os
from collections import defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
series = defaultdict(list)
with open(os.path.join(ROOT, "data/tensile-curves.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(f):
        series[r["brand"]].append((float(r["day"]), float(r["retention_pct"])))
plt.figure(figsize=(9, 5))
for brand, pts in sorted(series.items()):
    pts.sort()
    plt.plot([p[0] for p in pts], [p[1] for p in pts], marker="o", ms=3, label=brand)
plt.xlabel("Days after implantation")
plt.ylabel("Tensile-strength retention (%)")
plt.title("Manufacturer-stated tensile-strength retention (see data/tensile-curves.csv for sources)")
plt.grid(alpha=0.3); plt.legend(fontsize=7, ncol=2); plt.tight_layout()
out = os.path.join(ROOT, "docs/assets/tensile-retention.svg")
os.makedirs(os.path.dirname(out), exist_ok=True)
plt.savefig(out, format="svg")
print(f"wrote {out} with {len(series)} series")
