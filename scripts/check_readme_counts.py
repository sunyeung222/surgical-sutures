#!/usr/bin/env python3
"""Check README record-count claims against data/*.csv and DATASET_STATUS.json.

Why: README counts were hand-maintained and drifted. This is the pre-push
gate: every count declaration in README.md must parse via a known pattern
below and equal (a) the actual row count computed from data/*.csv and
(b) DATASET_STATUS.json where that file carries the same number.
A count-like declaration that no pattern parses is an ERROR (listed as
UNPARSED), never silently skipped -- when README wording changes, add a
pattern here in the same commit. Historical counts that cannot be derived
from current data (e.g. records removed to an outside quarantine file)
must be declared as ('historical', note) patterns; they are reported as
notes, not verified. Thresholds (e.g. "equipment >= 60") are not counts
of current data and are not claimed.

Usage: python3 scripts/check_readme_counts.py [--readme PATH] [--root PATH]
  --readme  check a copy of the README (e.g. a deliberately broken one)
            against this repository's data/status. Default: README.md.
  --root    repository root. Default: parent of this script's directory.
Exit code 0 only if every claim matches and nothing is unparsed.
Stdlib only.
"""
import argparse, csv, json, os, re, sys

# ---- repository-specific configuration -------------------------------------
# TABLE_MODE: how this README's data table states counts.
#   "records-column": | `data/x.csv` | 336 | contents |
#   "first-number":   | `data/x.csv` | 155 material/brand records ... |
#   "category-route": | Equipment | 164 | 23 | 9 | 132 |  (route splits)
TABLE_MODE = 'first-number'
CATEGORY_TABLES = {}  # category label -> data table name
ROUTE_COLUMNS = ["thermoformed", "direct_printed", "shared"]
# EXTRA_PATTERNS: (regex, [(group, label, spec), ...]) applied per line.
# spec: ("table", name) | ("sub", table, column, value) |
#       ("distinct", table, column) | ("known", table, column) |
#       ("unknown", table, column) | ("total",) | ("core",) |
#       ("tables_count",) | ("historical", note)
EXTRA_PATTERNS = [('(\\d[\\d,]*) brands', [(1, 'tensile-curves distinct brands', ('distinct', 'tensile-curves', 'brand'))]), ('(\\d[\\d,]*)\\s*条材料/品牌记录', [(1, 'sutures 条数（中文）', ('table', 'sutures'))]), ('(\\d[\\d,]*)\\s*条产品 SKU', [(1, 'products 条数（中文）', ('table', 'products'))]), ('(\\d[\\d,]*)\\s*个针码', [(1, 'needle-catalog 条数（中文）', ('table', 'needle-catalog'))]), ('(\\d[\\d,]*)\\s*条组织选线参考', [(1, 'tissue-guide 条数（中文）', ('table', 'tissue-guide'))]), ('(\\d[\\d,]*)\\s*条临床证据', [(1, 'evidence 条数（中文）', ('table', 'evidence'))]), ('(\\d[\\d,]*)\\s*个厂家明示强度保持点位', [(1, 'tensile-curves 条数（中文）', ('table', 'tensile-curves'))])]
# ----------------------------------------------------------------------------

GENERIC_PATTERNS = [
    (r"(\d[\d,]*) records in total", [(1, "total records", ("total",))]),
    (r"(\d[\d,]*) core records", [(1, "core records", ("core",))]),
    (r"总计\s*(\d[\d,]*)\s*条", [(1, "总计条数", ("total",))]),
    (r"核心\s*(\d[\d,]*)\s*条", [(1, "核心条数", ("core",))]),
]

# Count-like declarations the scanner insists on seeing parsed.
CANDIDATE_PATTERNS = [
    r"(?<![\d,≥])(\d[\d,]*)\s*(?:条|家|种|个|点位|针码)",
    r"(?<![\d,≥])(\d[\d,]*)\s+(?:records?|rows?|SKUs?|terms?|definitions?|points?|"
    r"brands?|companies|materials|devices|entries|tables?|codes?|RCTs?|"
    r"windows?)\b",
    # number + up to two qualifier words + unit, e.g. "999 widget records"
    r"(?<![\d,≥])(\d[\d,]*)\s+(?:[A-Za-z][\w-]*\s+){1,2}"
    r"(?:records?|rows?|SKUs?|terms?|definitions?|points?|brands?|"
    r"companies|materials|devices|entries|tables?|codes?|RCTs?|windows?)\b",
    r"(?<![\w/])(\d[\d,]*)/(\d[\d,]*)(?![\w])",  # fractions e.g. 61/142, not URLs/DOIs
    r"(\d[\d,]*)\s*≥",                  # actuals stated as 164≥60
]


def load_tables(root):
    tables = {}
    data_dir = os.path.join(root, "data")
    for fn in sorted(os.listdir(data_dir)):
        if fn.endswith(".csv"):
            with open(os.path.join(data_dir, fn), newline="",
                      encoding="utf-8-sig") as f:
                tables[fn[:-4]] = list(csv.DictReader(f))
    return tables


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--readme", default=None)
    ap.add_argument("--root", default=None)
    args = ap.parse_args()
    root = args.root or os.path.dirname(
        os.path.dirname(os.path.abspath(__file__)))
    readme_path = args.readme or os.path.join(root, "README.md")
    lines = open(readme_path, encoding="utf-8").read().splitlines()
    tables = load_tables(root)
    status_path = os.path.join(root, "DATASET_STATUS.json")
    status = json.load(open(status_path, encoding="utf-8")) \
        if os.path.exists(status_path) else None
    status_rows = {t["name"]: t["rows"] for t in status["tables"]} \
        if status else {}
    core_tables = (status or {}).get("core_tables") or [
        n for n in tables if n not in ("glossary", "data-dictionary")]

    def actual(spec):
        kind = spec[0]
        if kind == "table":
            return len(tables[spec[1]])
        if kind == "total":
            return sum(len(r) for r in tables.values())
        if kind == "core":
            return sum(len(tables[n]) for n in core_tables if n in tables)
        if kind == "tables_count":
            return len(tables)
        if kind == "sub":
            return sum(1 for r in tables[spec[1]]
                       if (r.get(spec[2]) or "").strip() == spec[3])
        if kind == "distinct":
            return len({(r.get(spec[2]) or "").strip()
                        for r in tables[spec[1]]})
        if kind == "known":
            return sum(1 for r in tables[spec[1]]
                       if (r.get(spec[2]) or "").strip().lower()
                       not in ("", "unknown"))
        if kind == "unknown":
            return sum(1 for r in tables[spec[1]]
                       if (r.get(spec[2]) or "").strip().lower()
                       in ("", "unknown"))
        return None  # historical

    claims = []  # dicts: label, value, spec, line (1-based), span

    def add(label, value, spec, lineno, span):
        claims.append({"label": label, "value": int(str(value).replace(",", "")),
                       "spec": spec, "line": lineno, "span": span})

    for i, line in enumerate(lines, 1):
        cells = [c.strip() for c in line.strip().strip("|").split("|")] \
            if line.strip().startswith("|") else []
        if TABLE_MODE in ("records-column", "first-number") and cells:
            m = re.fullmatch(r"`data/([\w-]+)\.csv`", cells[0])
            if m and len(cells) >= 2:
                if TABLE_MODE == "records-column":
                    n = re.fullmatch(r"(\d[\d,]*)", cells[1])
                    if n:
                        start = line.index(cells[1])
                        add(f"data/{m.group(1)}.csv records", n.group(1),
                            ("table", m.group(1)), i,
                            (start, start + len(cells[1])))
                else:
                    n = re.search(r"(\d[\d,]*)", cells[1])
                    if n:
                        start = line.index(cells[1]) + n.start(1)
                        add(f"data/{m.group(1)}.csv records", n.group(1),
                            ("table", m.group(1)), i,
                            (start, start + len(n.group(1))))
        if TABLE_MODE == "category-route" and len(cells) >= 5 \
                and cells[0] in CATEGORY_TABLES:
            table = CATEGORY_TABLES[cells[0]]
            pos = 0
            for j, spec in enumerate(
                    [("table", table)] +
                    [("sub", table, "route", r) for r in ROUTE_COLUMNS]):
                cell = cells[1 + j]
                n = re.search(r"(\d[\d,]*)", cell)
                if not n:
                    continue
                start = line.index(cell, pos) + n.start(1)
                pos = start + len(n.group(1))
                label = (f"{table} total" if j == 0 else
                         f"{table} route={ROUTE_COLUMNS[j - 1]}")
                add(label, n.group(1), spec, i, (start, start + len(n.group(1))))
                extra = re.search(r"\(\+(\d+) route unknown\)", cell)
                if extra:
                    s = line.index(cell) + extra.start(1)
                    add(f"{table} route=unknown", extra.group(1),
                        ("sub", table, "route", "unknown"), i,
                        (s, s + len(extra.group(1))))
        for pattern, groups in GENERIC_PATTERNS + EXTRA_PATTERNS:
            for m in re.finditer(pattern, line):
                for group, label, spec in groups:
                    add(label, m.group(group), spec, i, m.span(group))

    errors, notes = [], []

    # 1. Every parsed claim vs actual data (and vs status where applicable).
    for c in claims:
        if c["spec"][0] == "historical":
            notes.append(f"line {c['line']}: {c['label']} = {c['value']} "
                         f"(historical, not derivable from current data: "
                         f"{c['spec'][1]})")
            continue
        act = actual(c["spec"])
        if c["value"] != act:
            errors.append(f"MISMATCH line {c['line']}: {c['label']}: "
                          f"README={c['value']} vs data actual={act}")
        if status is not None:
            sval = None
            if c["spec"][0] == "table":
                sval = status_rows.get(c["spec"][1])
            elif c["spec"][0] in ("total", "core"):
                sval = status.get(c["spec"][0] + "_record_count")
            if sval is not None and c["value"] != sval:
                errors.append(f"MISMATCH line {c['line']}: {c['label']}: "
                              f"README={c['value']} vs "
                              f"DATASET_STATUS.json={sval}")

    # 2. DATASET_STATUS.json itself vs data (stale status must not pass).
    if status is None:
        errors.append("MISSING DATASET_STATUS.json (run scripts/status.py)")
    else:
        for name, rows in sorted(tables.items()):
            if status_rows.get(name) != len(rows):
                errors.append(f"STATUS-STALE data/{name}.csv: "
                              f"DATASET_STATUS.json={status_rows.get(name)} "
                              f"vs data actual={len(rows)} "
                              f"(run scripts/status.py)")
        for key, spec in (("total_record_count", ("total",)),
                          ("core_record_count", ("core",))):
            if status.get(key) != actual(spec):
                errors.append(f"STATUS-STALE {key}: "
                              f"DATASET_STATUS.json={status.get(key)} vs "
                              f"data actual={actual(spec)}")

    # 3. Coverage: every data table needs at least one README count claim.
    claimed = {c["spec"][1] for c in claims if c["spec"][0] == "table"}
    for name, rows in sorted(tables.items()):
        if name not in claimed:
            errors.append(f"NO-CLAIM data/{name}.csv: README states no count "
                          f"for this table (data actual={len(rows)})")

    # 4. Unparsed count-like declarations: error, never silent.
    spans = {}
    for c in claims:
        spans.setdefault(c["line"], []).append(c["span"])
    for i, line in enumerate(lines, 1):
        for pattern in CANDIDATE_PATTERNS:
            for m in re.finditer(pattern, line):
                for g in range(1, (m.lastindex or 0) + 1):
                    s, e = m.span(g)
                    if not any(s < ce and cs < e
                               for cs, ce in spans.get(i, [])):
                        errors.append(
                            f"UNPARSED line {i}: count-like declaration "
                            f"{m.group(0)!r} has no pattern in "
                            f"scripts/check_readme_counts.py: {line.strip()}")
                        break

    print(f"README: {readme_path}")
    print(f"claims parsed: {len(claims)} "
          f"({sum(1 for c in claims if c['spec'][0] != 'historical')} "
          f"checked against data, "
          f"{sum(1 for c in claims if c['spec'][0] == 'historical')} "
          f"historical notes)")
    for n in notes:
        print("NOTE " + n)
    if errors:
        print(f"FAIL: {len(errors)} problem(s):")
        for e in errors:
            print("  " + e)
        return 1
    print("PASS: all README counts match data/*.csv and DATASET_STATUS.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
