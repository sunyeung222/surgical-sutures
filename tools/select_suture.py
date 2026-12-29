#!/usr/bin/env python3
"""Suture candidate selector.

仅供研究教学，不用于临床决策。
Research/education only, not for clinical decision-making.

Filters data/tissue-guide.csv by tissue keyword and data/sutures.csv by
required support duration, then prints candidate material classes and
matching records with their sources.

Examples:
  python3 tools/select_suture.py --tissue fascia
  python3 tools/select_suture.py --tissue skin --support-days 7
  python3 tools/select_suture.py --list-tissues
  python3 tools/select_suture.py --self-test
"""
import argparse, csv, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

def read(name):
    with open(os.path.join(ROOT, "data", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def retention_days(text):
    """Longest day mentioned with a retention % in tensile_retention, else None."""
    days = [int(d) for d in re.findall(r"(\d+)\s*d\b", text or "")]
    return max(days) if days else None

def select(tissue, support_days=None):
    guide = read("tissue-guide.csv")
    sutures = read("sutures.csv")
    kw = tissue.lower()
    rows = [r for r in guide if kw in r["tissue"].lower()]
    out = []
    for r in rows:
        out.append({"tissue_row": r})
    cands = []
    if support_days is not None:
        for s in sutures:
            if s["absorbable"] != "absorbable":
                continue
            d = retention_days(s["tensile_retention"])
            if d is not None and d >= support_days:
                cands.append(s)
    return out, cands

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--tissue", help="tissue keyword, e.g. fascia, skin, bowel")
    p.add_argument("--support-days", type=int, default=None,
                   help="minimum days of documented tensile retention (absorbable only)")
    p.add_argument("--list-tissues", action="store_true")
    p.add_argument("--self-test", action="store_true")
    a = p.parse_args(argv)
    print("仅供研究教学，不用于临床决策。")
    print("Research/education only, not for clinical decision-making. Follow the product IFU.")
    if a.list_tissues:
        for r in read("tissue-guide.csv"):
            print("-", r["tissue"])
        return 0
    if a.self_test:
        rows, cands = select("fascia", 14)
        assert rows, "fascia row not found"
        assert cands, "no absorbable candidates with >=14d retention"
        rows2, _ = select("skin")
        assert rows2, "skin row not found"
        print(f"self-test OK: fascia rows={len(rows)}, candidates>=14d={len(cands)}, skin rows={len(rows2)}")
        return 0
    if not a.tissue:
        p.error("--tissue is required (or --list-tissues / --self-test)")
    rows, cands = select(a.tissue, a.support_days)
    if not rows:
        print(f"No tissue-guide row matches {a.tissue!r}. Try --list-tissues.")
        return 1
    for item in rows:
        r = item["tissue_row"]
        print(f"\n== {r['tissue']}")
        print(f"  healing: {r['healing_time']}")
        print(f"  support needed: {r['support_needed']}")
        print(f"  commonly used: {r['recommended_material_class']}")
        print(f"  typical USP: {r['typical_usp_sizes']} | needle: {r['needle_preference']}")
        print(f"  source: {r['source']}")
    if a.support_days is not None:
        print(f"\nAbsorbable records with documented retention >= {a.support_days}d: {len(cands)}")
        for s in cands[:20]:
            print(f"  - {s['material']} | {s['brand_examples']} | {s['tensile_retention']}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
