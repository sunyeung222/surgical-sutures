# Tutorial: from tables to tools (research/education only)

> **Not clinical advice.** This database and its tools summarise published
> manufacturer/literature data for research and education. Always follow
> the product IFU and clinical judgement.
> 仅供研究学习，不可直接用于临床；临床使用遵循产品说明书。

Pipeline: look up a material/product in the tables → screen candidates by
tissue and healing time → process your own bench-test data.
流程：查表 → 按组织与愈合周期筛选 → 处理自己的台架测试数据。

## 1. Look up the tables / 查表

All data are plain CSV in `data/`, every row with a `source` column
(values that could not be verified are marked `unknown`, never invented):

| File | Rows | What |
|---|---|---|
| `data/sutures.csv` | 136 | materials/brands: absorbable, structure, USP/metric sizes, tensile retention, absorption, needles, tissues, contraindications |
| `data/products.csv` | 638 | product SKUs (brand + size + needle combinations) |
| `data/needle-catalog.csv` | 75 | needle codes and cross-brand equivalents |
| `data/tissue-guide.csv` | 31 | tissue → healing/support needs → commonly used materials |
| `data/tensile-curves.csv` | 71 | tensile-retention points per brand (plottable) |
| `data/evidence.csv` | 66 | RCTs / systematic reviews with DOI |
| `data/regulatory.csv` | 57 | FDA 510(k) / NMPA / CE records |
| `data/usp-metric.csv` | 16 | USP ↔ metric ↔ diameter |

Example with plain shell tools:

```bash
grep -i "polydioxanone" data/sutures.csv | head
```

## 2. Size conversion / 规格换算

```bash
python3 tools/suture_size.py --usp 3-0
# USP 3-0 = metric 2, diameter 0.20-0.249 mm, gut metric 3 (0.30-0.339 mm)
```

## 3. Screen candidates by tissue and support time / 选线筛选

```bash
python3 tools/select_suture.py --list-tissues
python3 tools/select_suture.py --tissue fascia --support-days 14
```

Verified output (abridged): the tissue row (healing/support needs,
commonly used materials, typical USP, source guideline) followed by
`Absorbable records with documented retention >= 14d: 14` and the
candidate list with each record's documented retention profile, e.g.
PDS II `USP 3-0 and larger: 80% at 14d; 70% at 28d; 60% at 42d`.
Retention percentages use different denominators across brands
(initial strength vs USP/EP minimum knot strength) — the records say
which; do not compare percentages across denominators blindly.

## 4. Process bench-test data / 台架数据处理

Straight-pull, knot-pull and in-vitro degradation CSVs
(columns `group,test_type,value,unit[,day]`):

```bash
python3 tools/test_data.py examples/synthetic_bench_example.csv
python3 tools/test_data.py your_data.csv --plot out.png
```

The shipped example is **synthetic demonstration data, not measured**
(first line of the file says so). Verified output starts:

```
group           test_type                         day  n        mean      sd      min      max
synthetic-A     degradation_strength_retention    0    3      100.50    0.56    99.90   101.00
synthetic-A     knot_pull                              10     30.24    1.85    25.88    32.38
synthetic-A     straight_pull                          10     41.22    3.07    36.93    45.34
```

## 5. Troubleshooting / 常见报错

| Symptom | Fix |
|---|---|
| `select_suture.py` finds no tissue | run `--list-tissues` and copy a name/substring exactly |
| No candidates at large `--support-days` | documented retention data are sparse beyond ~42 d; lower the threshold and read `data/tensile-curves.csv` |
| `test_data.py` rejects the CSV | check the header is `group,test_type,value,unit[,day]` and values are numeric |
| A value reads `unknown` | it could not be verified from a public source; see the `source` column — do not guess it |

## 中文要点

- 先查 `data/` 八张表（每行带出处，查不到标 unknown），再用
  `select_suture.py` 按组织+支撑天数筛候选，注意不同品牌强度保持率
  分母不同（初始强度 vs USP/EP 最低结强度），不可直接横比。
- `test_data.py` 处理拉伸/打结/降解 CSV 出统计与图；示例数据为合成演示，非实测。
- 进阶专题见 `docs/advanced.md`（抗菌/倒刺/载药），选线流程图见
  `docs/selection-flowchart.md`。
