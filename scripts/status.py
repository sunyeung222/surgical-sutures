#!/usr/bin/env python3
"""Generate DATASET_STATUS.json from the data tables (stdlib only).

Every count in the output is computed from data/*.csv at run time; no
record numbers are hand-filled. The only hand-maintained values are the
CONFIG metadata below (identity, DOI, last-pushed snapshot), which must
be updated after each push/release. In particular `git_commit` records
the last pushed commit known to CONFIG: a status file cannot contain
the hash of the commit that introduces it, so after pushing, update
CONFIG and regenerate.

Usage: python3 scripts/status.py [--check]
  --check  regenerate in memory and fail if DATASET_STATUS.json differs
           in any field except generated_at (for CI / pre-push checks)
"""
import csv, json, os, re, subprocess, sys
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = {
    "dataset_id": "surgical-sutures",
    "zenodo_concept_doi": None,
    "zenodo_version_doi": "10.5281/zenodo.25675627",
    "last_pushed_commit": "673eb01",
    "last_pushed_at": "2026-12-28T17:35:00+08:00",
    "online_snapshot_at": "2026-12-28T21:41:00+08:00",
    "online_snapshot_source": "Phase 1 audit 2026-12-28: GitHub main README/data row counts read via connector; concept DOI not recorded in repo, left null rather than guessed",
    "online_snapshot_rows": {
        "sutures": 155,
        "products": 638,
        "evidence": 143,
        "regulatory": 211,
        "needle-catalog": 75,
        "tensile-curves": 71,
        "tissue-guide": 31,
        "usp-metric": 16,
        "needles": 7,
        "glossary": 18,
        "data-dictionary": 97
    }
}
# Tables excluded from the core record count (see core_definition).
NON_CORE = {"glossary", "data-dictionary"}

def table_stats(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames or []
        rows = list(reader)
    cells = [ (r.get(c) or "") for r in rows for c in fields ]
    empty = sum(1 for v in cells if not v.strip())
    unknown = sum(1 for v in cells if v.strip().lower() == "unknown")
    total = len(cells)
    name = os.path.splitext(os.path.basename(path))[0]
    return {
        "name": name,
        "file": "data/" + os.path.basename(path),
        "columns": fields,
        "rows": len(rows),
        "unique_rows": len({tuple((r.get(c) or "") for c in fields) for r in rows}),
        "first_field": fields[0] if fields else None,
        "first_field_unique": len({(r.get(fields[0]) or "") for r in rows}) if fields else 0,
        "empty_cells": empty,
        "unknown_cells": unknown,
        "completeness": round((total - empty) / total, 4) if total else None,
        "core_included": name not in NON_CORE,
    }

def dataset_version():
    zen = os.path.join(ROOT, ".zenodo.json")
    if os.path.exists(zen):
        v = json.load(open(zen, encoding="utf-8")).get("version")
        if v:
            return str(v).lstrip("v")
    cit = open(os.path.join(ROOT, "CITATION.cff"), encoding="utf-8").read()
    m = re.search(r'^version:\s*"?v?([0-9][^"\s]*)', cit, re.M)
    return m.group(1) if m else None

def dataset_name():
    cit = open(os.path.join(ROOT, "CITATION.cff"), encoding="utf-8").read()
    m = re.search(r'^title:\s*"?([^"\n]+)"?\s*$', cit, re.M)
    return m.group(1).strip() if m else CONFIG["dataset_id"]

def local_git_head():
    try:
        out = subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"],
                             capture_output=True, text=True, timeout=10)
        return out.stdout.strip() if out.returncode == 0 else None
    except Exception:
        return None

def build():
    data_dir = os.path.join(ROOT, "data")
    tables = [table_stats(os.path.join(data_dir, fn))
              for fn in sorted(os.listdir(data_dir)) if fn.endswith(".csv")]
    core = [t for t in tables if t["core_included"]]
    online = CONFIG.get("online_snapshot_rows") or {}
    diff = {t["name"]: t["rows"] - online[t["name"]]
            for t in tables if t["name"] in online}
    ahead = {k: v for k, v in diff.items() if v != 0}
    tz = timezone(timedelta(hours=8))
    return {
        "dataset_id": CONFIG["dataset_id"],
        "dataset_name": dataset_name(),
        "schema_version": None,
        "schema_version_note": "No schema version is declared in this repository yet.",
        "dataset_version": dataset_version(),
        "git_commit": CONFIG.get("last_pushed_commit"),
        "git_commit_note": ("Last pushed commit recorded in scripts/status.py CONFIG "
                            "(short hash as audited); a status file cannot contain "
                            "the hash of the commit that introduces it. Update "
                            "CONFIG after each push and regenerate."),
        "local_git_head": local_git_head(),
        "zenodo_concept_doi": CONFIG.get("zenodo_concept_doi"),
        "zenodo_version_doi": CONFIG.get("zenodo_version_doi"),
        "generated_at": datetime.now(tz).isoformat(timespec="seconds"),
        "generated_by": "scripts/status.py (counts computed from data/*.csv)",
        "tables": tables,
        "total_record_count": sum(t["rows"] for t in tables),
        "core_record_count": sum(t["rows"] for t in core),
        "core_definition": ("Sum of rows over all data/*.csv business tables, "
                            "excluding glossary.csv and data-dictionary.csv. "
                            "This is a record count across tables of different "
                            "kinds (entities, evidence, regulatory records, "
                            "reference rows), not a count of unique entities."),
        "core_tables": [t["name"] for t in core],
        "excluded_from_core": [t["name"] for t in tables if not t["core_included"]],
        "unknown_cells_total": sum(t["unknown_cells"] for t in tables),
        "unique_entity_estimate": None,
        "unique_entity_estimate_method": ("Not estimated: tables have no stable "
                            "cross-table entity IDs yet, so a unique-entity total "
                            "would be false precision. Per-table first_field_unique "
                            "is reported as the only defensible approximation."),
        "last_pushed_at": CONFIG.get("last_pushed_at"),
        "last_verified_at": None,
        "last_verified_note": ("Sample-based source re-verification (spot-check) "
                            "has not been run yet; scripts/validate.py checks "
                            "structure, not source truth."),
        "update_status": "accumulating" if ahead else "pushed",
        "update_status_definition": ("accumulating = local table row counts differ "
                            "from the last-pushed snapshot in CONFIG; pushed = "
                            "local counts match that snapshot. Row counts only: "
                            "same-count edits are not detected."),
        "local_vs_online": {
            "online_snapshot_at": CONFIG.get("online_snapshot_at"),
            "online_snapshot_source": CONFIG.get("online_snapshot_source"),
            "row_diff_local_minus_online": diff,
            "tables_ahead_or_behind": ahead,
            "summary": ("Local copy is ahead of the last pushed snapshot; "
                        "unpushed records are accumulating locally."
                        if ahead else
                        "Local row counts match the last pushed snapshot."),
        },
    }

def main():
    status = build()
    out = os.path.join(ROOT, "DATASET_STATUS.json")
    if "--check" in sys.argv[1:]:
        if not os.path.exists(out):
            print("DATASET_STATUS.json missing; run scripts/status.py"); return 1
        old = json.load(open(out, encoding="utf-8"))
        for d in (old, status):
            d.pop("generated_at", None); d.pop("local_git_head", None)
        if old != status:
            print("DATASET_STATUS.json is stale; run scripts/status.py"); return 1
        print("DATASET_STATUS.json up to date"); return 0
    with open(out, "w", encoding="utf-8") as f:
        json.dump(status, f, indent=2, ensure_ascii=False)
        f.write("\n")
    # Reload to prove the written file is valid JSON with sane totals.
    back = json.load(open(out, encoding="utf-8"))
    assert back["core_record_count"] == sum(
        t["rows"] for t in back["tables"] if t["core_included"])
    print(f"wrote DATASET_STATUS.json: core={back['core_record_count']} "
          f"total={back['total_record_count']} tables={len(back['tables'])} "
          f"update_status={back['update_status']}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
