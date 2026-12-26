# Suture selection flowchart / 缝线选线流程

> **Not medical advice / 非医疗建议.** This page is an information and education summary that organises
> public evidence (`data/evidence.csv`), manufacturer strength-retention points
> (`data/tensile-curves.csv`) and tissue healing summaries (`data/tissue-guide.csv`).
> It does not replace clinical judgement, local protocols, product instructions for use (IFU),
> or specialist advice for any individual patient.
> 本页仅为信息与教育汇总，整理公开证据、厂家强度保持点位与组织愈合概要；
> 不替代临床判断、本地规范、产品说明书（IFU）或针对具体患者的专科意见。

## How to read the data / 数据读法

- Start from the tissue and how long it needs support (`data/tissue-guide.csv`: e.g. skin
  about 5–14 days to epithelial closure; abdominal fascia needs support for several weeks;
  bowel anastomosis about 14–21 days; perineum is a short-support, pain-sensitive repair).
  先看组织及其所需支撑时长（见 `data/tissue-guide.csv`：皮肤上皮闭合约 5–14 天；
  腹壁筋膜需数周支撑；肠吻合约 14–21 天；会阴为短支撑且对疼痛敏感）。
- Then check that the suture still holds strength at that time
  (`data/tensile-curves.csv`). Manufacturer values are stated on different bases
  (percent of original strength, percent of USP strength, or percent of USP/EP minimum
  knot strength) and sometimes as ranges; where a range was stated, the lower bound is
  plotted and labelled as such. A day-0 value of 100% is the definitional anchor for
  "percent of original strength", not a measured point. Do not interpolate between points
  as if the curve were measured daily.
  再核对该时间点缝线是否仍有强度（见 `data/tensile-curves.csv`）。厂家数值口径不一
  （原始强度百分比、USP 强度百分比、USP/EP 最小结强度百分比），有时为区间；
  区间取下限并已标注。第 0 天 100% 是"原始强度百分比"的定义锚点，并非实测点。
  不要把点位之间插值当作逐日实测曲线。
- Then apply the evidence modifiers below (`data/evidence.csv`). Effect sizes there are
  copied from the cited abstracts; `unknown` means the abstract did not report a usable
  pooled effect size.
  最后叠加下述证据修正因素（见 `data/evidence.csv`）。效应量抄自所引摘要；
  `unknown` 表示摘要未报告可用的合并效应量。

## Evidence anchors used in the flowchart / 流程图引用的证据锚点

| Decision point / 决策点 | What the evidence says / 证据结论 | DOI |
|---|---|---|
| Antimicrobial coating / 抗菌涂层 | Meta-analyses underlying the WHO SSI guideline found lower SSI with triclosan-coated sutures (OR 0.72), but the large FALCON RCT in low-resource settings found no benefit (RR 0.90–0.98); individual RCTs in colorectal and sternal closure were also null, while a vein-harvest RCT was positive. 以 WHO 指南为据的 Meta 分析显示三氯生涂层缝线 SSI 更低（OR 0.72），但低资源环境的大型 FALCON RCT 未见获益（RR 0.90–0.98）；结直肠与胸骨关闭的单项 RCT 亦为阴性，大隐静脉取材伤口 RCT 为阳性。 | 10.1007/s10096-016-2765-y; 10.1016/S0140-6736(21)01548-8 |
| Fascial technique / 筋膜技术 | Small bites (5 mm × 5 mm) halved incisional hernia vs large bites in STITCH (13% vs 21%); Hughes closure did not beat standard mass closure in HART; suture-only closure had the most hernias in high-risk PRIMA patients. STITCH 中小针小咬（5 mm × 5 mm）切口疝约为大咬一半（13% vs 21%）；HART 中 Hughes 法未优于标准整块关闭；PRIMA 高危患者中单纯缝合疝最多。 | 10.1016/S0140-6736(15)60459-7; 10.1093/bjs/znac198; 10.1016/S0140-6736(17)31332-6 |
| Slowly vs fast absorbable fascia / 筋膜慢吸收 vs 快吸收 | MATCH found no material class superior when technique was held constant; an older RCT of PDS vs Vicryl fascia closure had few events and only marginal subgroup differences. MATCH 显示技术相同时无材料类别占优；较早的 PDS vs Vicryl 筋膜 RCT 事件数少，仅亚组差异临界。 | 10.1007/s00268-017-4393-9; 10.1007/s002689910120 |
| Barbed suture / 倒刺线 | Barbed closure consistently saves suturing time (uterus, vaginal cuff, knee, cosmetic) with broadly comparable complications, but cosmetic-surgery meta-analysis found more dehiscence and extrusion; scar aesthetics were mostly equivalent. 倒刺线在子宫、阴道残端、膝关节、整形中一致节省缝合时间，并发症大体相当；但整形 Meta 分析显示裂开与线头外露更多；瘢痕美观多为等效。 | 10.1111/aogs.14080; 10.1055/s-0040-1710373; 10.1016/j.bjps.2023.10.084; 10.1097/PRS.0000000000004552 |
| Monofilament vs multifilament (subcuticular) / 单丝 vs 编织（皮内） | Monofilament subcuticular closure at caesarean delivery was associated with lower SSI than multifilament (RR 0.71); poliglecaprone 25 beat polyglactin 910 in one RCT and was comparable in another. 剖宫产皮内单丝关闭 SSI 低于编织（RR 0.71）；聚卡普隆 25 在一项 RCT 中优于聚乳酸羟基乙酸 910，另一项中相当。 | 10.1016/j.jogc.2023.07.010; 10.1097/AOG.0000000000002200; 10.1016/j.ajogmf.2023.101256 |
| Skin: suture vs staples vs glue / 皮肤：缝线 vs 订皮机 vs 胶水 | Staples were faster but had more wound complications after caesarean and orthopaedic surgery in meta-analyses, while abdominal-surgery RCTs pooled to similar SSI; tissue adhesive had more dehiscence than suture (Cochrane). Meta 分析中订皮机更快但剖宫产与骨科术后伤口并发症更多，腹部手术 RCT 合并 SSI 相近；组织胶裂开多于缝线（Cochrane）。 | 10.1016/j.ajog.2014.12.020; 10.1136/bmj.c1199; 10.1371/journal.pone.0251022; 10.1002/14651858.CD004287.pub4 |
| Perineal repair / 会阴修复 | Synthetic absorbable beat catgut for short-term pain and resuturing (Cochrane); continuous technique beat interrupted for pain; fast-absorbing polyglactin reduced suture removal. 合成可吸收线在短期疼痛与再缝合上优于肠线（Cochrane）；连续缝合疼痛优于间断；快吸收聚乳酸羟基乙酸减少拆线需求。 | 10.1002/14651858.CD000006.pub2; 10.1002/14651858.CD000947.pub2 |
| Bowel anastomosis / 肠吻合 | Cochrane found no superiority of stapled over handsewn colorectal anastomosis. Cochrane 未发现吻合器优于手工缝合结直肠吻合。 | 10.1002/14651858.CD003144.pub2 |

## Flowchart / 流程图

```mermaid
flowchart TD
    A["Start: identify tissue and procedure<br/>起点：明确组织与术式<br/>(data/tissue-guide.csv)"] --> B{"How long must the suture<br/>support the tissue?<br/>缝线需支撑多久？"}
    B -->|"Days only / 仅数天<br/>skin, mucosa, perineum<br/>皮肤、黏膜、会阴"| C["Short-support candidates:<br/>fast-absorbing absorbable or<br/>removable non-absorbable monofilament<br/>短支撑候选：快吸收可吸收线<br/>或可拆除不可吸收单丝"]
    B -->|"About 2-4 weeks / 约 2-4 周<br/>subcutaneous, muscle, bowel<br/>皮下、肌肉、肠"| D["Medium-support candidates:<br/>absorbable braided or monofilament<br/>中支撑候选：可吸收编织或单丝"]
    B -->|"Several weeks or more / 数周以上<br/>fascia, tendon, ligament<br/>筋膜、肌腱、韧带"| E["Long-support candidates:<br/>slowly absorbable monofilament<br/>or non-absorbable where IFU allows<br/>长支撑候选：慢吸收单丝<br/>或 IFU 允许的不可吸收线"]
    C --> F{"Check strength at the<br/>required day<br/>核对所需天数的强度<br/>(data/tensile-curves.csv)"}
    D --> F
    E --> F
    F -->|"Strength already near zero<br/>强度已接近零"| B
    F -->|"Strength retained<br/>强度仍保留"| G{"High infection risk or<br/>contaminated field?<br/>感染风险高或污染术野？"}
    G -->|"Yes / 是"| H["Prefer monofilament over braided<br/>where evidence supports it;<br/>consider antimicrobial-coated<br/>suture per local protocol<br/>证据支持时单丝优先于编织；<br/>按本地规范考虑抗菌涂层线<br/>WHO meta OR 0.72 but FALCON null<br/>WHO Meta OR 0.72 但 FALCON 阴性"]
    G -->|"No / 否"| I["Braided or monofilament<br/>by handling and tissue<br/>按操作性与组织选编织或单丝"]
    H --> J{"High tension or<br/>hernia-risk fascia?<br/>张力高或筋膜疝风险高？"}
    I --> J
    J -->|"Yes / 是"| K["Technique matters as much as material:<br/>small bites 5 mm x 5 mm for elective<br/>midline fascia (STITCH 13% vs 21%);<br/>consider guideline / mesh pathways<br/>for high-risk patients (PRIMA)<br/>技术与材料同等重要：择期正中筋膜<br/>小针小咬；高危患者考虑指南/补片路径"]
    J -->|"No / 否"| L{"Cosmesis or removal<br/>burden a priority?<br/>美观或拆线负担优先？"}
    K --> L
    L -->|"Yes / 是"| M["Subcuticular absorbable monofilament<br/>often favoured; staples faster but<br/>more wound complications in caesarean<br/>and orthopaedic meta-analyses;<br/>glue: more dehiscence than suture<br/>皮内可吸收单丝常受青睐；订皮机更快<br/>但剖宫产/骨科 Meta 并发症更多；<br/>胶水裂开多于缝线"]
    L -->|"No / 否"| N{"Knot-tying difficult or<br/>time-critical closure?<br/>打结困难或关闭时间紧？"}
    M --> N
    N -->|"Yes / 是"| O["Consider barbed suture:<br/>saves suturing time (uterus, cuff,<br/>knee); watch dehiscence / extrusion<br/>signals in cosmetic surgery<br/>考虑倒刺线：节省缝合时间<br/>（子宫、残端、膝）；整形中<br/>注意裂开/外露信号"]
    N -->|"No / 否"| P["Conventional knotted suture<br/>传统打结缝线"]
    O --> Q["Final check: size, needle, IFU,<br/>allergy / material constraints,<br/>local protocol and documentation<br/>终检：规格、针型、IFU、过敏/<br/>材料限制、本地规范与记录"]
    P --> Q
    Q --> R["Reassess if tissue, tension,<br/>contamination or patient factors change<br/>组织、张力、污染或患者因素变化时重新评估"]
```

## Tissue-specific reminders / 分组织提醒

- **Fascia / 筋膜:** support is needed for weeks, so fast-absorbing materials whose
  strength is gone by about 2 weeks (see Vicryl Rapide and Caprosyn points) do not match
  the tissue-guide requirement; slowly absorbable monofilaments retain stated strength at
  4–6 weeks. 筋膜需数周支撑，约 2 周强度即消失的快吸收材料（如 Vicryl Rapide、
  Caprosyn 点位）与组织指南要求不匹配；慢吸收单丝在 4–6 周仍有明示强度。
- **Skin / 皮肤:** epithelial closure is early but tensile recovery is slow; the choice
  among subcuticular suture, staples and adhesive is mainly a wound-complication, speed
  and cosmesis trade-off in the evidence above, not a strength-duration problem alone.
  皮肤上皮闭合早但抗张恢复慢；皮内缝线、订皮机与胶水的选择在上述证据中主要是
  伤口并发症、速度与美观的权衡，不只是强度时长问题。
- **Perineum / 会阴:** synthetic absorbable materials and continuous technique reduced
  short-term pain vs catgut and interrupted sutures in Cochrane reviews; fast-absorbing
  variants reduced suture removal. Cochrane 综述中合成可吸收材料与连续缝合较肠线与
  间断缝合减少短期疼痛；快吸收变体减少拆线。
- **Bowel / 肠:** handsewn and stapled colorectal anastomosis were not shown superior to
  one another; perfusion, tension and technique remain central and are outside a
  material-only flowchart. 结直肠手工与吻合器吻合未显示一方占优；血供、张力与技术
  仍是核心，不在纯材料流程图范围内。
- **Catgut / 肠线:** manufacturer points show rapid, variable strength loss and the
  perineal evidence favours synthetic alternatives; treat catgut curves as the least
  predictable in `data/tensile-curves.csv`. 厂家点位显示肠线强度下降快且变异大，
  会阴证据倾向合成替代品；肠线曲线应视为该表中可预测性最低者。

## Sources / 来源

- `data/evidence.csv` — 36 RCT / systematic review / meta-analysis rows, each with a DOI
  verified against the publisher or PubMed record and an effect size copied from the
  abstract (or `unknown`). 36 条 RCT/系统综述/Meta 分析，每条 DOI 经出版方或 PubMed
  记录核实，效应量抄自摘要（或标 `unknown`）。
- `data/tensile-curves.csv` — manufacturer-stated strength-retention points only; no
  interpolation. Ranges are plotted at their labelled lower bound; day-0 100% is the
  definitional anchor described above. 仅厂家明示强度保持点位，不插值；区间取标注
  下限；第 0 天 100% 为上述定义锚点。
- `data/tissue-guide.csv` — tissue healing time, support duration, material class,
  typical sizes and needle preference with per-row sources. 组织愈合时间、支撑时长、
  材料类别、常用规格与针型偏好，逐行附来源。
