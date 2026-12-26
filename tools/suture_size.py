#!/usr/bin/env python3
"""USP <-> metric (EP) <-> diameter conversion for surgical sutures.

Data: ../data/usp-metric.csv (USP monograph diameter limits).
Usage:
  python3 suture_size.py --usp 3-0
  python3 suture_size.py --metric 2
  python3 suture_size.py --diameter 0.22
  python3 suture_size.py --self-test
"""
import argparse, csv, os, sys

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "usp-metric.csv")

def load():
    with open(DATA, newline="") as f:
        return list(csv.DictReader(f))

def by_usp(rows, usp):
    usp = usp.strip().replace("/", "-")
    for r in rows:
        if r["usp_size"] == usp:
            return r
    return None

def by_metric(rows, metric):
    return [r for r in rows if r["metric_size_synthetic"] == str(metric).strip()]

def by_diameter(rows, d):
    hits = [r for r in rows if float(r["diameter_min_mm"]) <= d <= float(r["diameter_max_mm"])]
    if hits:
        return hits
    # nearest by midpoint
    return [min(rows, key=lambda r: abs((float(r["diameter_min_mm"]) + float(r["diameter_max_mm"])) / 2 - d))]

def fmt(r):
    gut = f", gut metric {r['metric_size_gut']} ({r['diameter_gut_mm']} mm)" if r["metric_size_gut"] else ""
    return (f"USP {r['usp_size']} = metric {r['metric_size_synthetic']}, "
            f"diameter {r['diameter_min_mm']}-{r['diameter_max_mm']} mm{gut}")

def self_test(rows):
    assert by_usp(rows, "3-0")["metric_size_synthetic"] == "2"
    assert by_usp(rows, "3/0")["usp_size"] == "3-0"
    assert by_usp(rows, "0")["metric_size_synthetic"] == "3.5"
    assert by_metric(rows, "2")[0]["usp_size"] == "3-0"
    assert by_diameter(rows, 0.22)[0]["usp_size"] == "3-0"
    assert by_diameter(rows, 0.045)[0]["usp_size"] == "8-0"
    assert by_usp(rows, "99-0") is None
    print(f"self-test OK ({len(rows)} sizes)")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--usp"); p.add_argument("--metric")
    p.add_argument("--diameter", type=float); p.add_argument("--self-test", action="store_true")
    a = p.parse_args()
    rows = load()
    if a.self_test:
        self_test(rows); return
    if a.usp:
        r = by_usp(rows, a.usp)
        print(fmt(r) if r else f"unknown USP size: {a.usp}"); sys.exit(0 if r else 1)
    if a.metric:
        hits = by_metric(rows, a.metric)
        print("\n".join(fmt(r) for r in hits) if hits else f"unknown metric size: {a.metric}")
        sys.exit(0 if hits else 1)
    if a.diameter is not None:
        print("\n".join(fmt(r) for r in by_diameter(rows, a.diameter))); return
    p.print_help()

if __name__ == "__main__":
    main()
