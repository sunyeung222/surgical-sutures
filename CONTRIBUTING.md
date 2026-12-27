# Contributing / 贡献指南

Corrections and additions are welcome via pull request.

## Rules
- Every data value must cite a verifiable source in the `source` field
  (manufacturer IFU/catalogue, standard, or peer-reviewed paper with DOI).
- If a value cannot be verified, mark it `unknown` （待核实） — never guess.
- No patient data, no proprietary manufacturing data, no copied catalogue
  text beyond short factual fields.
- Glossary terms need a verifiable source before `status=verified`; brand
  names are aliases/product records, not generic terms. New CSV fields must
  be added to `data/data-dictionary.csv` in the same change.
- Run `python3 scripts/validate.py` and `python3 -m pytest tests/ -q`
  (or `python3 tests/run_tests.py`) before submitting.
- Code contributions are licensed Apache-2.0; data contributions CC BY 4.0.

## 中文
欢迎 PR 修正与补充。每条数据必须在 `source` 字段给出可核查出处
（厂家 IFU/目录、标准或带 DOI 的文献）；查不到标 `unknown`（待核实），
不编造。不提交患者数据与专有制造数据。提交前跑校验与测试。
术语标 `verified` 前须有可核查来源；品牌名只作别名/产品记录。新增 CSV 字段须同步登记数据字典。代码贡献按 Apache-2.0、数据贡献按 CC BY 4.0 授权。
