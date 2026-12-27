#!/usr/bin/env python3
"""Validate the surgical-sutures dataset. Exit 1 on any error."""
import csv, glob, os, sys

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


glossary = read("glossary.csv")
seen_term_ids, seen_terms, seen_abbr = set(), set(), {}
for i, r in enumerate(glossary, 2):
    for field in ("term_id", "term_en", "term_zh", "scope", "status"):
        if not (r.get(field) or "").strip():
            errors.append(f"glossary.csv line {i}: empty {field}")
    if r["term_id"] in seen_term_ids:
        errors.append(f"glossary.csv line {i}: duplicate term_id {r['term_id']}")
    seen_term_ids.add(r["term_id"])
    term_key = r["term_en"].strip().lower()
    if term_key in seen_terms:
        errors.append(f"glossary.csv line {i}: duplicate term_en {r['term_en']!r}")
    seen_terms.add(term_key)
    if r["status"] not in ("verified", "pending-source", "deprecated"):
        errors.append(f"glossary.csv line {i}: bad status {r['status']!r}")
    if r["status"] == "verified":
        for field in ("definition_en", "definition_zh", "source"):
            if not (r.get(field) or "").strip():
                errors.append(f"glossary.csv line {i}: verified term missing {field}")
        if "http" not in r["source"]:
            errors.append(f"glossary.csv line {i}: verified term source has no URL")
    abbr = (r.get("abbreviation") or "").strip()
    if abbr:
        key = (abbr.lower(), r["scope"].strip().lower())
        if key in seen_abbr and seen_abbr[key] != r["term_en"]:
            errors.append(f"glossary.csv line {i}: abbreviation {abbr!r} already used in scope {r['scope']!r}")
        seen_abbr[key] = r["term_en"]

dictionary = read("data-dictionary.csv")
seen_dict = set()
for i, r in enumerate(dictionary, 2):
    for field in ("table", "field", "description_en", "description_zh", "unit",
                  "allowed_values", "unknown_semantics", "source_requirement"):
        if not (r.get(field) or "").strip():
            errors.append(f"data-dictionary.csv line {i}: empty {field}")
    key = (r["table"], r["field"])
    if key in seen_dict:
        errors.append(f"data-dictionary.csv line {i}: duplicate {key}")
    seen_dict.add(key)

for path in sorted(glob.glob(os.path.join(ROOT, "data", "*.csv"))):
    table = os.path.basename(path)
    with open(path, newline="") as f:
        header = next(csv.reader(f))
    for field in header:
        if (table, field) not in seen_dict:
            errors.append(f"data-dictionary.csv: missing {table}:{field}")
    for dict_table, dict_field in seen_dict:
        if dict_table == table and dict_field not in header:
            errors.append(f"data-dictionary.csv: stale {table}:{dict_field}")

glossary_doc_path = os.path.join(ROOT, "docs", "glossary.md")
if os.path.exists(glossary_doc_path):
    with open(glossary_doc_path, encoding="utf-8") as f:
        glossary_doc = f.read()
    for r in glossary:
        if r["term_en"] not in glossary_doc:
            errors.append(f"docs/glossary.md: missing term {r['term_en']!r}")
else:
    errors.append("docs/glossary.md: missing")

for w in warnings:
    print("WARN:", w)
if errors:
    for e in errors:
        print("ERROR:", e)
    sys.exit(1)
print(f"OK: {len(sutures)} suture records, {len(products)} products, {len(catalog)} needle codes, "
      f"{len(guide)} tissue-guide rows, {len(evidence)} evidence rows, {len(curves)} tensile-curve points, "
      f"{len(regulatory)} regulatory records, {len(usp)} USP sizes, {len(needles)} needle types, "
      f"{len(glossary)} glossary terms, {len(dictionary)} data-dictionary fields; "
      f"{len(warnings)} unknown-value warnings")
