# surgical-sutures v0.2.0

Research and education only — not for direct clinical use. Every record carries a source; unverified values are marked `unknown`, never guessed.

## What's new since v0.1.0

- Bilingual controlled glossary: `docs/glossary.md` + `data/glossary.csv` — 18 verified terms (absorbable/non-absorbable, monofilament/multifilament/braided, tensile strength retention vs absorption time, USP vs metric size, needle point geometry/arc, swaged needle, barbed and antibacterial-coated sutures, knot security, memory, capillarity, tissue reactivity), each with a verifiable source.
- Data dictionary: `data/data-dictionary.csv` — 97 fields across 11 tables (unit, allowed values, `unknown` semantics, source requirement).
- Validator now checks glossary sources/abbreviations, dictionary coverage of every CSV field, and glossary completeness.
- Data expansion since v0.1.0 counts: sutures 155, products 638, needle codes 75, tissue-guide rows 31, evidence 79, tensile-curve points 71, regulatory records 137, USP sizes 16, needle types 7.

## Validation

- `python3 scripts/validate.py` — OK (85 `unknown`-value warnings retained honestly).
- `python3 tests/run_tests.py` — ALL TESTS PASSED.

## Licence

Code Apache-2.0; own data/docs CC BY 4.0. Third-party material remains under its own licence; only bibliographic references are included.
