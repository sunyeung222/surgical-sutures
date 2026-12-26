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

products = read("products.csv")
seen_codes = set()
for i, r in enumerate(products, 2):
    for field in ("product_code", "brand", "manufacturer", "material", "usp_size", "source"):
        if not (r.get(field) or "").strip():
            errors.append(f"products.csv line {i}: empty {field}")
    if r["product_code"] in seen_codes:
        errors.append(f"products.csv line {i}: duplicate product_code {r['product_code']}")
    seen_codes.add(r["product_code"])
    if "http" not in r["source"]:
        errors.append(f"products.csv line {i}: source has no URL")

catalog = read("needle-catalog.csv")
seen_needles = set()
for i, r in enumerate(catalog, 2):
    for field in ("needle_code", "manufacturer", "point_type", "length_mm", "source"):
        if not (r.get(field) or "").strip():
            errors.append(f"needle-catalog.csv line {i}: empty {field}")
    key = (r["needle_code"], r["manufacturer"])
    if key in seen_needles:
        errors.append(f"needle-catalog.csv line {i}: duplicate {key}")
    seen_needles.add(key)
    if "http" not in r["source"]:
        errors.append(f"needle-catalog.csv line {i}: source has no URL")

guide = read("tissue-guide.csv")
for i, r in enumerate(guide, 2):
    for field in ("tissue", "healing_time", "recommended_material_class", "source"):
        if not (r.get(field) or "").strip():
            errors.append(f"tissue-guide.csv line {i}: empty {field}")
    if "http" not in r["source"]:
        errors.append(f"tissue-guide.csv line {i}: source has no URL")

evidence = read("evidence.csv")
seen_dois = set()
for i, r in enumerate(evidence, 2):
    for field in ("topic", "study_type", "year", "key_finding", "doi", "source"):
        if not (r.get(field) or "").strip():
            errors.append(f"evidence.csv line {i}: empty {field}")
    if r["doi"] in seen_dois:
        errors.append(f"evidence.csv line {i}: duplicate DOI {r['doi']}")
    seen_dois.add(r["doi"])
    if "http" not in r["source"]:
        errors.append(f"evidence.csv line {i}: source has no URL")

curves = read("tensile-curves.csv")
for i, r in enumerate(curves, 2):
    for field in ("brand", "material", "day", "retention_pct", "source"):
        if not (r.get(field) or "").strip():
            errors.append(f"tensile-curves.csv line {i}: empty {field}")
    try:
        if not (0 <= float(r["retention_pct"]) <= 100):
            errors.append(f"tensile-curves.csv line {i}: retention_pct out of range")
        if float(r["day"]) < 0:
            errors.append(f"tensile-curves.csv line {i}: negative day")
    except ValueError:
        errors.append(f"tensile-curves.csv line {i}: non-numeric day/retention_pct")
    if "http" not in r["source"]:
        errors.append(f"tensile-curves.csv line {i}: source has no URL")

regulatory = read("regulatory.csv")
for i, r in enumerate(regulatory, 2):
    for field in ("product_line", "manufacturer", "region", "registration_type", "registration_number", "source"):
        if not (r.get(field) or "").strip():
            errors.append(f"regulatory.csv line {i}: empty {field}")
    if "http" not in r["source"]:
        errors.append(f"regulatory.csv line {i}: source has no URL")
    if r["registration_number"].strip() == "unknown":
        warnings.append(f"regulatory.csv line {i} ({r['product_line']}): registration number unverified, marked unknown")

for w in warnings:
    print("WARN:", w)
if errors:
    for e in errors:
        print("ERROR:", e)
    sys.exit(1)
print(f"OK: {len(sutures)} suture records, {len(products)} products, {len(catalog)} needle codes, "
      f"{len(guide)} tissue-guide rows, {len(evidence)} evidence rows, {len(curves)} tensile-curve points, "
      f"{len(regulatory)} regulatory records, {len(usp)} USP sizes, {len(needles)} needle types; "
      f"{len(warnings)} unknown-value warnings")
