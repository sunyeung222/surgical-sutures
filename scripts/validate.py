#!/usr/bin/env python3
"""Validate the surgical-sutures dataset. Exit 1 on any error."""
import csv, os, sys

ROOT = os.path.join(os.path.dirname(__file__), "..")
errors, warnings = [], []

def read(name):
    with open(os.path.join(ROOT, "data", name), newline="") as f:
        return list(csv.DictReader(f))

sutures = read("sutures.csv")
required = ["material", "brand_examples", "absorbable", "structure", "usp_sizes",
            "metric_sizes", "tensile_retention", "absorption_time", "needle_types",
            "typical_tissues", "contraindications", "source"]
for i, r in enumerate(sutures, 2):
    for field in required:
        if not (r.get(field) or "").strip():
            errors.append(f"sutures.csv line {i}: empty {field}")
    if r["absorbable"] not in ("absorbable", "nonabsorbable"):
        errors.append(f"sutures.csv line {i}: bad absorbable value {r['absorbable']!r}")
    if "http" not in r["source"]:
        errors.append(f"sutures.csv line {i}: source has no URL")
    if "unknown" in r["tensile_retention"] or "unknown" in r["absorption_time"]:
        warnings.append(f"sutures.csv line {i} ({r['material']}): unverified value marked unknown")

usp = read("usp-metric.csv")
seen = set()
for i, r in enumerate(usp, 2):
    if r["usp_size"] in seen:
        errors.append(f"usp-metric.csv line {i}: duplicate USP {r['usp_size']}")
    seen.add(r["usp_size"])
    if float(r["diameter_min_mm"]) > float(r["diameter_max_mm"]):
        errors.append(f"usp-metric.csv line {i}: diameter range inverted")
    if not r["source"].strip():
        errors.append(f"usp-metric.csv line {i}: empty source")

needles = read("needles.csv")
for i, r in enumerate(needles, 2):
    for field in ("needle_type", "geometry", "typical_tissues", "source"):
        if not (r.get(field) or "").strip():
            errors.append(f"needles.csv line {i}: empty {field}")

for w in warnings:
    print("WARN:", w)
if errors:
    for e in errors:
        print("ERROR:", e)
    sys.exit(1)
print(f"OK: {len(sutures)} suture records, {len(usp)} USP sizes, {len(needles)} needle types; "
      f"{len(warnings)} unknown-value warnings")
