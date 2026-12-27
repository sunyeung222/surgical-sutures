# Changelog

## v0.2.0 — 2026-12-27

- Added bilingual controlled glossary: `docs/glossary.md` + `data/glossary.csv`
  (18 verified terms, each with source).
- Added `data/data-dictionary.csv` (97 fields across 11 tables: unit, allowed
  values, `unknown` semantics, source requirement).
- `scripts/validate.py` now checks glossary sources/abbreviations, dictionary
  coverage of every CSV field, and glossary doc completeness.

## v0.1.0 — 2026-12-27

First public release. Research/education only, not for clinical use.

### Data (every record sourced; unverified values marked `unknown`)
- `data/sutures.csv` — 136 material/brand records
- `data/products.csv` — 638 product SKUs
- `data/needle-catalog.csv` — 75 needle codes
- `data/tissue-guide.csv` — 31 tissue-guide rows
- `data/tensile-curves.csv` — 71 tensile-retention points
- `data/evidence.csv` — 66 evidence records (DOI-verified)
- `data/regulatory.csv` — 57 regulatory records (FDA/NMPA/CE)
- `data/usp-metric.csv` — 16 USP/metric sizes; `data/needles.csv` — 7 needle types

### Tools (self-tested)
- `tools/select_suture.py` — screen candidates by tissue + support days
- `tools/suture_size.py` — USP/metric/diameter conversion
- `tools/test_data.py` — straight-pull / knot-pull / degradation CSV statistics + plot
- `scripts/validate.py`, `tests/run_tests.py`

### Docs
- Bilingual README, `docs/tutorial.md`, selection flowchart, advanced
  topics (antibacterial/barbed/drug-loaded), history, FAQ, veterinary
- `CITATION.cff`, `CONTRIBUTING.md`, issue templates, `.zenodo.json`

### Licence
- Code Apache-2.0; data/docs CC BY 4.0; third-party content per cited source.
