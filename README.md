# surgical-sutures

A structured, open dataset of surgical suture materials: composition, construction,
USP/metric sizes, tensile-strength retention, absorption time, needle types,
typical tissues, contraindications — with a source for every record.

Maintained by [@sunyeung222](https://github.com/sunyeung222).

> **Not medical advice.** This is an information and manufacturing-reference
> dataset. Suture selection is a clinical decision; always follow the
> manufacturer's instructions for use (IFU) for the exact product code.

## Data tables

| File | Contents |
|---|---|
| `data/sutures.csv` | 36 material/brand records (PGA, PGLA incl. rapid, PDO, poliglecaprone, polyglyconate, glycomer, polyglytone, plain/chromic/fast gut, PP, nylon, polyester, silk, stainless steel, PVDF, UHMWPE, ePTFE, polybutester, barbed variants, cotton) |
| `data/usp-metric.csv` | USP size ↔ metric (EP) size ↔ diameter limits (mm), synthetic and surgical-gut scales |
| `data/needles.csv` | Needle point geometries and typical tissues |

Fields in `sutures.csv`: `material, brand_examples, absorbable, structure,
usp_sizes, metric_sizes, tensile_retention, absorption_time, needle_types,
typical_tissues, contraindications, source`.

Values that could not be verified against a manufacturer IFU/catalogue or
peer-reviewed source are marked `unknown` rather than guessed. Where sources
conflict, manufacturer IFU values are preferred and the conflict is noted in
the cell (e.g. PGA absorption).

## Tools

```bash
# USP -> metric + diameter range
python3 tools/suture_size.py --usp 3-0
# metric -> USP
python3 tools/suture_size.py --metric 2
# diameter (mm) -> nearest USP size
python3 tools/suture_size.py --diameter 0.22
# self-test
python3 tools/suture_size.py --self-test
```

## Validation

```bash
python3 scripts/validate.py
```

Checks required fields are non-empty, every record has a source, absorbable
values are from the controlled vocabulary, and size tables are consistent.

## Contributing

Corrections welcome via pull request. Every changed value must cite a
manufacturer IFU/catalogue, a standard, or a peer-reviewed source in the
`source` field. Do not add patient data or proprietary manufacturing data.

## Licence

- Code (`tools/`, `scripts/`): MIT — see `LICENSE`.
- Data (`data/`): CC BY 4.0 — see `data/LICENSE`. Please cite this repository.

---

## 中文说明

手术缝合线结构化开放数据库：材料、结构（单丝/编织）、USP 与公制规格、
抗张强度保持、吸收时间、针型、适用组织与禁忌，每条记录带出处。
查不到可靠出处的数值标 `unknown`，不编造；数值冲突时以厂家 IFU 为准并注明。

**非医疗建议**：本库为信息与制造参考，临床选线请遵循具体产品 IFU。

用法：`python3 tools/suture_size.py --usp 3-0` 做规格换算；
`python3 scripts/validate.py` 做数据校验。
许可证：代码 MIT，数据 CC BY 4.0（引用请注明本仓库）。
