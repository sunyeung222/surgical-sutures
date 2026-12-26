# Benchmark: surgical-sutures vs. neighbouring GitHub repositories

Checked 2026-12-26 via the GitHub `search_repositories` API (sorted by stars,
descending) and root-directory listings (`get_file_contents`). Only values
actually returned by those calls are reported; anything not inspected is
marked `not checked`. Maintainer: [@sunyeung222](https://github.com/sunyeung222).

## Search landscape

| Query | Total repositories returned |
|---|---|
| `surgical suture` | 51 |
| `sutures` | 216 |
| `suture database` | 0 |
| `surgical sutures dataset` | 3 |
| `suture material` / `suture materials` | 3 |
| `wound closure suture` | 0 |
| `suture chart` | 0 |
| `absorbable suture` | 3 |
| `suture selection` | 2 |

No repository found in these searches is a structured, source-cited dataset of
suture materials. The nearest neighbours are a robotic-suturing simulation, an
educational suture-selection web app, a bioabsorbable-materials comparison
spreadsheet, an image-classification project, and an annotation GUI.

## Competitor / neighbour table (top 5 by relevance, stars as returned)

| Repository | Stars | Forks | Last updated (UTC) | What it is | Content scale checked |
|---|---|---|---|---|---|
| [surgical-robotics-ai/surgical_robotics_challenge](https://github.com/surgical-robotics-ai/surgical_robotics_challenge) | 127 | 61 | 2026-11-30 | Interactive robot-assisted suturing simulation (Python/ROS) — adjacent, not a materials dataset | 18 root entries (code, launch scripts, docs, media); record count not applicable / not checked |
| [PCASOlab/Surgical-Annotation-Studio](https://github.com/PCASOlab/Surgical-Annotation-Studio) | 3 | 1 | 2026-10-14 | Annotation GUI for suture identification/scoring and needle tracking | 11 root entries (Python app: `core/`, `io_utils/`, `widgets/`, `main.py`); dataset records not checked |
| [ritik1290/Suture-selection-guide-v2](https://github.com/ritik1290/Suture-selection-guide-v2) | 2 | not checked | 2026-04-26 | Interactive educational web app on suture types and selection criteria — closest in intent | 11 root entries (static HTML/JS: `index.html`, `comparison.html`, `types.html`, `needles.html`, `main.js`, `resources/`); number of suture types covered not checked; no structured data file in root listing |
| [mxsolopov/surgical-sutures-classification](https://github.com/mxsolopov/surgical-sutures-classification) | 2 | 0 | 2026-06-25 | Jupyter-notebook classification project with a `dataset/` directory | 6 root entries (2 notebooks, `dataset/`, `code and results/`); image/record count inside `dataset/` not checked |
| [fahmiwael/compare-between-Bioabsorbable-materials-](https://github.com/fahmiwael/compare-between-Bioabsorbable-materials-) | 1 | not checked | 2026-04-26 | Comparison of bioabsorbable polymers (PLA/PGA/PLGA family) incl. suture use | 2 root entries: one spreadsheet (`Bioasorbable Materials.xlsx`, 18,478 bytes) + README; row count inside the spreadsheet not checked |

For scale, the broad `sutures` query's other top hits are unrelated to suture
materials (e.g. an avatar/NeRF project at 38 stars, a VR surgery simulator at
12 stars); they are not competitors and are omitted from the table.

## This repository

| Item | Value at check date |
|---|---|
| Repository | [sunyeung222/surgical-sutures](https://github.com/sunyeung222/surgical-sutures) |
| Stars / forks | 0 / 0 |
| Last updated (UTC) | 2026-12-26 |
| `data/sutures.csv` | 88 material/brand records, 12 fields each |
| `data/products.csv` | 129 product SKUs |
| `data/needle-catalog.csv` | 75 needle codes |
| `data/tissue-guide.csv` | 31 tissue rows |
| `data/usp-metric.csv` | 16 data rows (USP ↔ metric ↔ diameter limits) |
| `data/needles.csv` | 7 data rows (needle point geometries) |
| Tools | `tools/suture_size.py` (USP/metric/diameter conversion, self-test) |
| Validation | `scripts/validate.py` (required fields, per-record source, controlled vocabulary, size-table consistency) |
| Licence | Code MIT; data CC BY 4.0 |

## Positioning

The gap this repository fills: **structured CSV data where every record
carries its own source**, plus a validator and a size-conversion tool. The
neighbours above offer simulation, annotation, teaching pages, image
classification, or a single spreadsheet — none provides a machine-readable,
per-record-cited table of composition, construction, USP/metric sizes,
tensile-strength retention, absorption time, needle types, typical tissues and
contraindications that other tools can consume directly. Unverified values are
marked `unknown` rather than guessed, which the teaching/spreadsheet
neighbours do not visibly do (their cell-level sourcing was not checked).

## Scale targets

1. **Completeness first:** eliminate `unknown` cells in the current records (first 5 Medtronic unknowns resolved 2026-12-26 from manufacturer tech sheets)
   wherever a manufacturer IFU/tech sheet states a value (Medtronic brands
   Polysorb, Maxon, Biosyn, Caprosyn, V-Loc are the first batch), keeping the
   manufacturer wording and denominator (e.g. "% of USP/EP minimum" is not
   "% of initial strength").
2. **Coverage:** grow beyond 88 records toward the full mainstream catalogue
   space (additional manufacturers and variants, e.g. barbed variants split by
   absorption class) only with a citable source per record — target roughly
   88 records before adding new tables.
3. **Tables:** expand `needles.csv` (7 rows) and add needle-code cross
   references only where a manufacturer chart supports them.
4. **Tooling:** keep `validate.py` as the gate for every data change; extend
   `suture_size.py` only against the checked size table.
5. **Discoverability:** since `suture database` and `suture chart` return zero
   repositories, keep those phrases in the README/topics so the dataset is
   findable as the structured reference in this niche. Star count is a lagging
   indicator (currently 0); the near-term goal is correctness and coverage,
   not stars.

## Method note

Star/fork counts and update times are point-in-time values from the GitHub
search API on 2026-12-26 and will drift. Content scale was checked only at
root-directory level; nested record counts marked `not checked` were not
inspected and should not be inferred.
