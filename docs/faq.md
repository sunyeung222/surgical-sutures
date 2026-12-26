# Frequently asked questions / 常见问题

> **Not medical advice / 非医疗建议.** Answers below explain how to read this
> dataset and the public literature it cites. They do not recommend a suture
> for any patient, wound or procedure. Clinical selection, and any use of a
> specific product code, must follow local protocol and the manufacturer's
> instructions for use (IFU).
> 以下回答说明如何读本数据集及其所引公开文献，不为任何患者、伤口或手术
> 推荐缝线。临床选线与具体产品使用须遵循本地规范与厂家说明书（IFU）。

## 1. How do USP and metric (EP) sizes convert? / USP 与公制（EP）规格如何换算？

EN: They are two labels for diameter bands, not a formula. In
`data/usp-metric.csv` (16 rows, USP diameter limits summarised at
https://medprocura.com/pages/suture-size-chart), synthetic USP 5-0 = metric 1
(0.10–0.149 mm), 4-0 = 1.5 (0.15–0.199 mm), 3-0 = 2 (0.20–0.249 mm),
2-0 = 3 (0.30–0.339 mm), 0 = 3.5 (0.35–0.399 mm), 1 = 4, 2 = 5, 3 = 6.
More zeros means finer (9-0 is metric 0.3); plain numbers mean coarser.
Surgical gut uses a different metric column in the same table (e.g. USP 3-0
gut = metric 3, 0.30–0.339 mm), so always state which scale you mean. Use
`python3 tools/suture_size.py --usp 3-0` (or `--metric`, `--diameter`) instead
of converting from memory.

中文：两者是直径区间的两种标签，非公式。`data/usp-metric.csv` 中合成线
USP 5-0=公制 1（0.10–0.149 mm）、4-0=1.5、3-0=2、2-0=3、0=3.5、1=4、2=5；
0 越多越细，纯数字越大越粗。肠线公制列不同（如 USP 3-0 肠线=公制 3），
须注明哪套标尺。换算用 `tools/suture_size.py`，勿凭记忆。

## 2. Absorbable or non-absorbable — what is the selection logic? / 可吸收还是不可吸收，逻辑是什么？

EN: Start from how long the tissue needs mechanical support
(`data/tissue-guide.csv`, 31 rows: e.g. skin epithelial closure about
5–14 days, bowel anastomosis about 14–21 days, abdominal fascia several
weeks), then check the suture still holds strength at that time
(`data/tensile-curves.csv`, `data/sutures.csv`). Absorbable suits support
that should disappear once healing carries the load, and avoids removal or a
permanent foreign body; non-absorbable suits permanent or very prolonged
support (e.g. many vascular, tendon/ligament and retention uses in the tissue
guide) at the cost of a retained implant and possible sinus/extrusion. Many
absorbable IFUs also exclude specific tissues (e.g. Vicryl: not for
cardiovascular and neurological tissues, per the Ethicon chart in the CSV
source field) — exclusions override generic logic. See
`docs/selection-flowchart.md` for the full decision sequence.

中文：先看组织需支撑多久（`data/tissue-guide.csv`：皮肤上皮闭合约 5–14 天、
肠吻合约 14–21 天、腹壁筋膜数周），再核该时点缝线强度
（`data/tensile-curves.csv`、`data/sutures.csv`）。可吸收适愈合后应消失的
支撑，免拆线与永久异物；不可吸收适永久/超长支撑（如多类血管、肌腱/韧带），
代价为留置植入与可能的窦道/排出。IFU 的组织排除（如 Vicryl 不用于心血管与
神经组织）优先于通用逻辑。完整流程见 `docs/selection-flowchart.md`。

## 3. Monofilament or braided multifilament? / 单丝还是编织多丝？

EN: A monofilament is one smooth strand: lower tissue drag, no interstices
for bacteria to shelter in, generally lower capillarity, but more memory,
stiffer handling and knot slippage if throws are insufficient (polypropylene
and nylon rows in `data/sutures.csv` record exactly these caveats). A braided
multifilament (e.g. PGA, polyglactin 910, braided polyester/nylon) handles
and knots more forgivingly and is often coated to reduce friction, but its
interstices can wick fluid and harbour bacteria — the mechanism behind
capillarity/bacterial-transport studies
(https://pubmed.ncbi.nlm.nih.gov/16433602/) and behind preferring
monofilament in many contaminated-field discussions since polypropylene was
reported for contaminated wounds in 1962
(https://pubmed.ncbi.nlm.nih.gov/13923961/). Neither is universally "better";
the CSV `structure` field lets you filter by construction before comparing
strength profiles.

中文：单丝为一根光滑丝：拖曳小、无间隙藏菌、毛细作用低，但记忆性强、手感
硬、道数不足易滑结（聚丙烯、尼龙行已注明）。编织多丝（PGA、聚乳酸羟基
乙酸 910 等）手感与打结更宽容，常带减摩涂层，但间隙可虹吸液体、藏匿细菌
（毛细/细菌转运研究 https://pubmed.ncbi.nlm.nih.gov/16433602/）。无普遍
优劣；先用 CSV 的 `structure` 字段按结构筛选，再比强度曲线。

## 4. How is needle point type chosen? / 针尖类型如何选？

EN: By how the needle should pass tissue, summarised in `data/needles.csv`
(7 geometries, sourced to the Ethicon suture chart
https://jnjmedtech.com/system/files/pdf/Ethicon%20Suture%20Chart.pdf):
taper point (round body) splits rather than cuts fibres — bowel, vessels,
muscle, fascia, subcuticular; reverse cutting (triangular, edge on outer
curve) for skin/tendon/tough tissue with less cut-out than conventional
cutting (edge on inner curve); spatula/side-cutting for ophthalmic lamellar
work; blunt point for friable liver/kidney/spleen/cervix and needlestick
reduction; taper-cut for calcified/tough and cardiovascular tissue; diamond
point for microsurgery/ophthalmic. Needle code, length and arc for specific
products are in `data/needle-catalog.csv` (75 codes) and
`data/products.csv`; point type alone does not define a product.

中文：按针应如何穿过组织选，见 `data/needles.csv`（7 种几何，源 Ethicon
缝线表）：圆针（锥尖）分开而非切割纤维——肠、血管、肌肉、筋膜、皮内；
反角针（三角、外弯刃）用于皮肤/肌腱/坚韧组织，切出风险低于正角针（内弯刃）；
铲针用于眼科层间；钝针用于脆弱肝/肾/脾/宫颈并减少针刺伤；锥切针用于钙化/
坚韧与心血管组织；菱形针用于显微/眼科。具体针码、长度、弧度见
`data/needle-catalog.csv` 与 `data/products.csv`。

## 5. Tensile-strength retention vs absorption time — what is the difference? / 强度保持与吸收时间有何区别？

EN: They measure different clocks. Retention is how much breaking strength
remains at a stated day; absorption is how long until the material mass is
gone. Strength is lost long before mass disappears: Vicryl in this dataset
retains 75% at 14 days, 50% at 21 days, 25% at 28 days, yet absorption takes
56–70 days; PDS II (USP 3-0 and larger) retains 80%/70%/60% at 14/28/42 days
with 182–238 days absorption (`data/sutures.csv`). Choosing by absorption
time alone therefore overstates support. Also check the denominator:
manufacturers state retention as percent of original strength, of USP
strength, or of USP/EP minimum knot strength, sometimes as ranges — the
flowchart page warns not to interpolate points as a daily curve
(`docs/selection-flowchart.md`, `data/tensile-curves.csv`).

中文：两只不同的钟。强度保持是某日剩余断裂强度，吸收是材料质量消失所需
时间；失强远早于消失：Vicryl 本库记 14/21/28 天 75%/50%/25%，吸收却需
56–70 天；PDS II（USP 3-0 及更粗）14/28/42 天 80%/70%/60%，吸收 182–238 天。
只看吸收时间会高估支撑。另须看分母口径（原始强度/USP 强度/USP·EP 最小结
强度百分比，有时为区间），勿把点位插值成逐日曲线。

## 6. Do antibacterial (triclosan-coated) sutures work? / 抗菌（三氯生涂层）线有效吗？

EN: Mixed evidence, recorded study-by-study in `data/evidence.csv` (36 rows
with DOIs). Meta-analyses underlying the WHO SSI guideline found lower
surgical-site infection with triclosan-coated sutures (flowchart anchor:
OR 0.72), and a vein-harvest RCT was positive; but the FALCON multicentre RCT
in low-income/middle-income settings found no benefit (RR 0.90–0.98 in the
flowchart summary), and colorectal and sternal-closure RCTs were null. So
"triclosan-coated" is a product attribute (Vicryl Plus, PDS Plus, Monocryl
Plus in `data/sutures.csv`, with triclosan sensitivity listed), not a
guaranteed outcome; effect depends on setting, procedure and baseline SSI
risk. Read the primary rows before quoting a pooled number.

中文：证据不一致，逐研究记于 `data/evidence.csv`（36 条带 DOI）。WHO SSI
指南所据 Meta 分析示三氯生涂层线感染更低（流程图锚点 OR 0.72），静脉取材
RCT 阳性；但低/中收入环境 FALCON 大型 RCT 无获益（RR 0.90–0.98），结直肠与
胸骨关闭 RCT 阴性。故"三氯生涂层"是产品属性（Vicryl Plus、PDS Plus、
Monocryl Plus，注三氯生敏感），非效果保证；引用合并数值前读原文行。

## 7. Barbed sutures: advantages and disadvantages? / 倒刺线优缺点？

EN: Advantages claimed and partly evidenced: no knot tying, self-anchoring
barbs distribute tension along the strand, shorter closure/operative time in
several meta-analyses (caesarean, knee arthroplasty, gynaecologic laparoscopy
rows in `data/evidence.csv`). Disadvantages/signals: cosmetic-surgery pooling
found more wound dehiscence and suture extrusion despite faster closure;
barbs can complicate removal/revision, direction and bite technique matter
(unidirectional vs bidirectional designs), and some IFUs exclude
cardiovascular/neurological/microsurgery uses (Stratafix row). Absorption and
retention are variant-specific (e.g. V-Loc 90 vs 180 in `data/sutures.csv`),
so "barbed" alone specifies neither strength nor duration. History and design
evolution: `docs/history.md` §7.

中文：优点（部分有证据）：免打结、倒刺自锚分散张力，多项 Meta 分析关闭/
手术时间更短（剖宫产、膝关节置换、妇科腹腔镜行）。缺点/信号：整形汇总示
裂开与排出更多；倒刺使取出/修正更难，方向与进针技术重要（单向/双向），
部分 IFU 排除心血管/神经/显微用途。吸收与强度因型号而异（V-Loc 90 vs 180），
"倒刺"本身不定义强度与时长。演进见 `docs/history.md` 第 7 节。

## 8. How should sutures be stored? / 缝线如何储存？

EN: Follow the exact product IFU and carton labelling — this dataset does not
record storage conditions per SKU, and conditions differ by material
(absorbable hydrolysis-sensitive polymers, gut in fluid vs dry packs, coated
and barbed variants). General principles consistent with manufacturer IFUs
retrieved for this repository's veterinary/human rows (e.g. KRUUSE PD-X IFU
https://kruuse.com/Files/Files/Pdf/INT/KRUUSE_PD-X_Synthetic_Absorbable_Suture_IFU.pdf):
keep in the unopened sterile barrier, within the labelled temperature range,
away from moisture, direct heat and sunlight, and do not use if the package
is damaged. Do not transfer a temperature limit from one brand's IFU to
another; if the label/IFU cannot be read, treat storage history as unknown
rather than assuming compliance.

中文：以具体产品 IFU 与外盒标签为准——本库未逐 SKU 记录储存条件，且因
材料而异（水解敏感可吸收聚合物、液体肠线与干包、涂层/倒刺型号）。与厂家
IFU 一致的通则（如 KRUUSE PD-X IFU）：保持无菌屏障未开封、在标注温度范围
内、避潮湿/直热/日晒，包装破损不用。勿把一品牌温度限移用于另一品牌；
标签/IFU 不可读时，储存史应视为未知，勿假设合规。

## 9. Can expired sutures be used? / 过期缝线能用吗？

EN: No — not on the basis of anything in this repository. The expiry date is
the manufacturer's validated limit for sterility and material performance
(including strength retention for absorbables); beyond it neither is assured,
and a damaged sterile barrier voids sterility regardless of date. This
dataset records no "grace period" and no re-sterilisation route, because none
was verified from a manufacturer IFU. Expired or damaged stock should be
quarantined and disposed of / returned per local medical-device policy, not
downgraded to training or veterinary use unless a written local policy and
the product labelling explicitly allow that — see Q14 on labelling asymmetry.

中文：不能——本库无任何依据支持使用。有效期是厂家验证的无菌与材料性能
（含可吸收线强度保持）上限，超期两者均无保证；无菌屏障破损则不论日期
无菌失效。本库未记录任何"宽限期"或再灭菌路径，因未从厂家 IFU 核实。
过期/破损库存应隔离并按本地医疗器械政策处置/退回，勿降级培训或兽用，
除非本地书面政策与产品标签明确允许（见 Q14 标签不对称）。

## 10. Veterinary vs human sutures — what actually differs? / 兽用与人用缝线实际差在哪？

EN: Mostly envelope, packaging and labelling, not polymer families: the same
polyglactin 910, poliglecaprone, polydioxanone, PGA, chromic gut, nylon,
polypropylene and steel appear in both. Veterinary practice uses the heavy
end far more (general practice roughly USP 4-0 to 3, cow hide to USP 5;
KRUUSE PGA to USP 6 on a 48 mm needle), longer swaged strands (equine
42–60 inch), bright/fluorescent colours for dark skin/hair/bloody fields,
and reel formats that human ranges have largely dropped. Full bilingual
detail, sources and the 10 veterinary rows in `data/sutures.csv`:
`docs/veterinary.md`. Human absorption figures should not be assumed
identical for veterinary reel products whose figures are unpublished
(`unknown` in the CSV).

中文：主要差在规格包络、包装与标签，非聚合物族：两边同为聚乳酸羟基乙酸 910、
聚卡普隆、聚对二氧环己酮、PGA、铬制肠线、尼龙、聚丙烯、不锈钢。兽医粗端
用得多（常规约 USP 4-0 至 3，牛皮至 USP 5；KRUUSE PGA 至 USP 6 配 48 mm 针），
带针线更长（马用 42–60 英寸），颜色鲜艳/荧光便于深色皮肤被毛血野定位，
且保留人用已少见的卷轴装。双语详情、来源与本库 10 条兽医记录见
`docs/veterinary.md`。人用吸收数值勿默认等同未公开数值的兽医卷轴产品。

## 11. What does "non-absorbable" really promise? / "不可吸收"到底保证什么？

EN: That the material is classed as not absorbed, not that strength is
unchanged forever. Polypropylene rows are recorded as permanent with knot-
slippage caveats; nylon (Ethilon/Nurolon, Dafilon, Trulon rows) is recorded
as nominally permanent with gradual hydrolysis-related strength loss over
years in vivo, and at least one manufacturer states it should not be used
where permanent retention of tensile strength is required (Healthium Trulon
source in `data/sutures.csv`). Silk and other natural non-absorbables likewise
degrade over time. Always read the `tensile_retention` and
`contraindications` cells, not only the `absorbable` flag.

中文：保证材料类别为不吸收，非强度永不变。聚丙烯行记永久并注滑结；尼龙
（Ethilon/Nurolon、Dafilon、Trulon 行）记名义永久、体内多年渐进水解失强，
至少一家厂家明言需永久保持强度处勿用。丝线等天然不可吸收材料同样随时间
降解。须读 `tensile_retention` 与 `contraindications` 单元格，勿只看
`absorbable` 标志。

## 12. Why do some cells say `unknown`? / 为什么有些单元格写 `unknown`？

EN: Because no manufacturer IFU/catalogue or peer-reviewed source stating the
value was verified for that record. This repository marks unverified values
`unknown` rather than estimating from a similar brand, and where sources
conflict it prefers the manufacturer IFU and notes the conflict in the cell
(e.g. PGA absorption, Q5/`data/sutures.csv`). An `unknown` is therefore a
statement about evidence, not about the product: the value may exist in a
non-public IFU. Corrections are welcome with a citable source in the
`source` field (see README "Contributing"); `scripts/validate.py` enforces a
source URL on every record.

中文：因该记录未核实到载明该值的厂家 IFU/目录或同行评审来源。本库标
`unknown` 而非借相似品牌估算；来源冲突时以厂家 IFU 为准并在单元格注明
（如 PGA 吸收）。`unknown` 是证据陈述，非产品陈述：数值可能存在于非公开
IFU。欢迎附可引来源更正（见 README）；`scripts/validate.py` 强制每条记录
带来源 URL。

## 13. Coated vs uncoated braided sutures? / 编织线涂层与未涂层有何别？

EN: Coating mainly changes handling: lower coefficient of friction, easier
passage through tissue and knot run-down, at some cost to knot security if
throws are not adjusted. The Dexon lineage is the historical example —
uncoated Dexon, then coated Dexon Plus, then Dexon II with improved coating
(`docs/history.md` §4, sourced to
https://pmc.ncbi.nlm.nih.gov/articles/PMC3046193/). Antibacterial coating is
a separate, pharmacological layer (Q6), not merely a friction coating; do not
conflate "coated" (e.g. coated polyglactin 910) with "antibacterial"
(triclosan Plus family) when filtering `data/sutures.csv` — check
`material` and `brand_examples` together.

中文：涂层主要改变手感：摩擦系数低、穿组织与推结更顺，代价是道数不调整时
结牢固度受影响。Dexon 谱系为历史例——未涂层 Dexon、涂层 Dexon Plus、
改良涂层 Dexon II（`docs/history.md` 第 4 节）。抗菌涂层是另一药理层（Q6），
非单纯减摩；筛选 `data/sutures.csv` 时勿混"涂层"（如涂层聚乳酸羟基乙酸 910）
与"抗菌"（三氯生 Plus 家族），须同看 `material` 与 `brand_examples`。

## 14. Same polymer, human label vs veterinary label — interchangeable? / 同聚合物人用与兽用标签可互换吗？

EN: Not by assumption. `docs/veterinary.md` §5 documents the asymmetry: some
veterinary products state "for veterinary use only", human-labelled
equivalents of the same polymer are widely used in animals, and at least one
raw-material supplier (Samyang Biopharm) explicitly supplies absorbable
suture material for both human and animal finished sutures. Regulatory
labelling, species indication, sterility validation and pack configuration
are product-specific; identical polymer names in `data/sutures.csv` do not
establish interchangeability in either direction. Check the local label and
species indication for the exact product code.

中文：不可假设互换。`docs/veterinary.md` 第 5 节记此不对称：部分兽医产品
标"仅供兽医使用"，同聚合物人用标签产品在动物中广泛使用，至少一家原料商
（Samyang Biopharm）明确为人/动物成品线供料。法规标签、物种适应证、无菌
验证与包装构型均为产品特异；`data/sutures.csv` 中聚合物名相同不证明任一
方向可互换。须核具体产品码的本地标签与物种适应证。

## 15. Where do I verify a number before citing it? / 引用数值前去哪核实？

EN: In this order: (1) the record's own `source` URL in the CSV
(`data/sutures.csv`, `data/evidence.csv`, `data/usp-metric.csv`,
`data/needles.csv`, `data/tissue-guide.csv`); (2) the manufacturer IFU for the
exact product code in `data/products.csv`; (3) the primary paper behind any
DOI in `data/evidence.csv`. If the CSV cell says `unknown` or notes a
conflict, cite that status rather than a neighbouring brand's value.
Background reading: `docs/history.md` (materials evolution),
`docs/selection-flowchart.md` (decision sequence and evidence anchors),
`docs/veterinary.md` (species differences), `docs/benchmark.md` (how this
dataset compares with neighbouring repositories).

中文：顺序如下：（1）CSV 记录自身的 `source` URL；（2）`data/products.csv`
具体产品码的厂家 IFU；（3）`data/evidence.csv` DOI 背后的原文。单元格为
`unknown` 或注冲突时，引用该状态，勿借邻近品牌数值。背景阅读：
`docs/history.md`（材料演进）、`docs/selection-flowchart.md`（决策流程与证据
锚点）、`docs/veterinary.md`（物种差异）、`docs/benchmark.md`（与邻近仓库比较）。
