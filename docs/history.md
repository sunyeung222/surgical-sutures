# History of suture materials / 缝线材料发展史

> **Not medical advice / 非医疗建议.** This page is a historical and
> manufacturing-reference summary. It does not recommend a suture for any
> patient or procedure; selection is a clinical decision and the
> manufacturer's instructions for use (IFU) for the exact product code govern.
> 本页为历史与制造参考汇总，不为任何患者或手术推荐缝线；选线属临床决策，
> 以具体产品说明书（IFU）为准。

Dates and names below are only those stated in the cited sources. Where
sources disagree or a date could not be verified, the text says so rather
than guessing. Product performance values for current brands are in
`data/sutures.csv`, not repeated here as history.

## 1. Ancient materials: linen, silk, gut / 古代材料：亚麻、丝、肠线

Suture is among the oldest surgical tools. A peer-reviewed historical review
traces surgical experience with suture materials to approximately 3000 BCE,
notes plant fibres, hair, tendons and wool in ancient Egyptian remains, and
quotes the Edwin Smith papyrus (codified, per that review, in 1600 BCE) on
drawing a wound together with two strips of linen. The same review identifies
the *Samhita* attributed to the Indian surgeon Sushruta (spelled "Susruta" in
that review; dated there to 500 BCE) as the first known document specifically
discussing suturing techniques, including bow string made of sheep upper
small intestine used as suture, and explains "catgut" as deriving from
"kitgat" (fiddle string), not from cats. For Rome, the review dates
Aurelius Cornelius Celsus (25 BCE–50 CE) and his eight-volume *De Re Medicina*
to about 50 CE, crediting him with describing braided suture and ligatures for
haemostasis, and describes Galen of Pergamon (131–211 CE in that review) as
the first to describe gut string for sewing severed tendons in gladiators,
also recommending silk when available. Linen and silk therefore appear early
as plant/animal fibres that could be spun, braided and knotted, while gut
offered an animal collagen strand that the body could eventually break down —
the ancestor of today's plain and chromic gut rows in `data/sutures.csv`.

中文摘要：缝线是最古老的外科工具之一。综述将经验追溯至约公元前 3000 年，
埃及有植物纤维、毛发、肌腱与羊毛，Edwin Smith 纸草提到以亚麻条拉拢伤口；
Sushruta 的 *Samhita*（该综述断代约公元前 500 年）已述羊小肠弦作缝线，
"catgut" 源于琴弦而非猫。Celsus（约公元 50 年著书）述编织线与结扎止血，
Galen 述肠弦缝肌腱并推荐丝线。

Sources: Muffly et al., "The history and evolution of sutures in pelvic
surgery", *Journal of the Royal Society of Medicine* 2011,
https://pmc.ncbi.nlm.nih.gov/articles/PMC3046193/

## 2. Cautery, ligature and the long natural-material era / 烙术、结扎与天然材料长时期

The same review describes cautery as the standard for wound haemostasis by
the eighth century, with suture knowledge preserved and intermittently
revived: Rhazes (850–923, as dated there) continued catgut lute strings for
abdominal wall repair and used horse hair; Avicenna (980–1037) noted rapid
dissolution of sutures in infection and described pig's bristles as a natural
monofilament; Ambroise Paré (1510–1590) re-introduced suture ligation after
amputation instead of boiling-oil cautery and used fine linen strips and silk
for vascular ligatures. The pattern is instructive for a materials dataset:
for well over a millennium the material set barely changed (linen, silk,
cotton, hair, gut, later silver wire), and progress came mainly from
technique — ligature instead of cautery, avoiding dead space, and recognising
infection signs that Celsus had already named (*calor, rubor, tumor, dolor*).

中文摘要：8 世纪前后烙术为止血主流，缝线知识间歇复兴：Rhazes 用肠线与马毛，
Avicenna 注意感染中缝线快速溶解并述猪鬃单丝，Paré 以结扎替代沸油烙术、
用亚麻与丝结扎血管。千余年材料集变化不大，进步主要在技术。

Sources: https://pmc.ncbi.nlm.nih.gov/articles/PMC3046193/

## 3. Lister, antisepsis and chromic catgut / Lister、无菌观念与铬制肠线

The turning point was infection control, not a new fibre. The historical
review dates Joseph Lister's antiseptic publication to 1867 and his first
human experiment with the new suture technique to 12 December 1867, quoting
healing "without any suppuration". Lister used carbolic acid on suture
material, instruments, dressings and wounds, steeped catgut in carbolic acid
in olive oil, and — unhappy with catgut handling — developed chromic catgut
in 1881 (the review's figure caption adds that the chromic preparation used
sheep intestine treated with chromic acid; a separate paper is devoted to
Lister's development of chromic catgut). Chromium-salt treatment cross-links
collagen and extends how long gut retains strength in the body, which is why
"plain gut" and "chromic gut" remain distinct rows with different absorption
profiles in `data/sutures.csv`. The review also notes the later sterilisation
succession: glass tubes of liquid packaging replaced by gamma irradiation in
the late 1950s, with ethylene oxide or gamma irradiation primary today, and
suture-size standardisation by the United States Pharmacopeia in 1937.

中文摘要：转折点是感染控制而非新纤维。Lister 1867 年发表防腐体系并做首例
人体实验，以石炭酸处理缝线、器械与伤口，1881 年发展铬制肠线；铬盐交联
胶原、延长强度保持，故普通肠线与铬制肠线至今分列。1937 年 USP 统一规格，
1950 年代末伽马辐照取代液体玻璃管包装。

Sources: https://pmc.ncbi.nlm.nih.gov/articles/PMC3046193/ ;
"Requirements for medical research — perceptions from Joseph Lister's
development of chromic catgut" https://pmc.ncbi.nlm.nih.gov/articles/PMC1292956/

## 4. Synthetic absorbables: PGA/Dexon, polyglactin 910, polydioxanone / 合成可吸收线

Catgut remained the staple absorbable through the 1930s, with silk and cotton
as non-absorbables, per the historical review. It states that in the 1960s
chemists developed over 40 new synthetic absorbable polymers including
polyglycolic acid (PGA) and polylactic acid, and that Davis & Geck produced
the synthetic absorbable suture Dexon in 1972, followed shortly by a coated
Dexon Plus and then Dexon II with an improved low-friction coating. PGA is a
braided multifilament degraded by hydrolysis; this dataset records Dexon II
tensile retention of 89% at 7 days, 63% at 14 days and 17% at 21 days, with
absorption figures that differ between literature and coated-PGA tables
(90–120 vs 60–90 days) — the conflict is kept visible in the CSV rather than
averaged away. Polyglactin 910 (Vicryl) is the glycolide–lactide copolymer
successor family: braided, coated, recorded here at 75% strength at 14 days,
50% at 21 days, 25% at 28 days and 56–70 days absorption. Polydioxanone
(PDS II) moved the absorbable concept to a monofilament with a much longer
profile: 182–238 days absorption in this dataset, with size-dependent
retention (e.g. USP 3-0 and larger: 80% at 14 days, 70% at 28 days, 60% at
42 days). Exact launch years for the polyglactin and polydioxanone brands are
not asserted here because they were not verified from a primary source in
this pass; the sequence — braided PGA first, then copolymer braids, then
long-retention absorbable monofilaments — is the historically robust point.
Synthetic absorbables replaced enzymatic, variable gut breakdown with more
predictable hydrolysis, at the cost of new variables (coating, dye, size
dependence) that a dataset must record per brand.

中文摘要：肠线至 1930 年代仍为可吸收主力。1960 年代出现 40 余种合成可吸收
聚合物，Davis & Geck 1972 年推出 PGA 编织线 Dexon，其后涂层版 Dexon Plus/II。
聚乳酸羟基乙酸 910（Vicryl）为共聚编织线，本库记 14 天 75%、吸收 56–70 天；
聚对二氧环己酮（PDS II）为长效单丝，吸收 182–238 天。两品牌确切上市年份
本次未核一手来源，不臆测。合成线以可预测水解替代肠线酶解的变异性。

Sources: https://pmc.ncbi.nlm.nih.gov/articles/PMC3046193/ ;
dataset rows and their manufacturer/literature sources in `data/sutures.csv`
(Dexon II, Vicryl, PDS II), incl. Ethicon suture chart
https://jnjmedtech.com/system/files/pdf/Ethicon%20Suture%20Chart.pdf and
https://pmc.ncbi.nlm.nih.gov/articles/PMC2760901/

## 5. Non-absorbable monofilaments: nylon and polypropylene / 不可吸收单丝：尼龙与聚丙烯

In parallel, synthetic non-absorbables displaced silk and silver wire where
permanent support or low reactivity was wanted. Polypropylene monofilament
was reported in *JAMA* in 1962 under the title "Polypropylene monofilament.
A new, biologically inert suture for closing contaminated wounds" — an early
statement of the monofilament argument: a single smooth strand has no
interstices to harbour bacteria and provokes little tissue reaction, which is
why polypropylene (e.g. Prolene in `data/sutures.csv`) became a standard for
vascular and contaminated-field work, balanced against knot slippage if
throws are insufficient. Nylon (polyamide 6/6.6, e.g. Ethilon monofilament
and Nurolon braided in this dataset) brought high strength and elasticity for
skin and ophthalmic sizes, but the dataset records its caveat explicitly:
nominally permanent, yet subject to gradual hydrolysis-related strength loss
over years in vivo, with memory that demands adequate throws for knot
security. "Non-absorbable" is therefore a regulatory/material class, not a
promise of unchanged strength forever — a distinction the FAQ expands.

中文摘要：合成不可吸收线在需永久支撑或低反应处取代丝线与银线。聚丙烯单丝
1962 年 JAMA 报道称其生物惰性、适污染伤口：光滑单丝无间隙藏菌、反应小，
但结易滑。尼龙强度高、弹性好，然本库注明其体内多年渐进水解失强、记忆性
要求足够打结道数。"不可吸收"是材料类别，非强度永不变的承诺。

Sources: Usher et al., *JAMA* 1962, https://pubmed.ncbi.nlm.nih.gov/13923961/ ;
dataset rows in `data/sutures.csv` (Prolene, Ethilon, Nurolon) with Ethicon
suture chart https://jnjmedtech.com/system/files/pdf/Ethicon%20Suture%20Chart.pdf

## 6. Antibacterial (triclosan) coatings / 抗菌（三氯生）涂层

The next layer was pharmacological: coating an existing suture with an
antibacterial agent. Ethicon's Vicryl Plus (polyglactin 910 with triclosan)
is described in trade reporting as the first-ever antibacterial suture to
receive FDA clearance, and the FDA 510(k) record K022715 covers "Coated
Vicryl Plus Antibacterial (Polyglactin 910) Suture"; triclosan versions of
polydioxanone (PDS Plus) and poliglecaprone 25 (Monocryl Plus) followed in
the same family, all recorded in `data/sutures.csv` with triclosan
sensitivity as a contraindication. Evidence, however, is mixed rather than
settled: meta-analyses underlying the WHO surgical-site-infection guideline
found lower SSI with triclosan-coated sutures, while the large FALCON trial
in low-resource settings and individual colorectal and sternal-closure RCTs
found no benefit, and a vein-harvest RCT was positive — see
`data/evidence.csv` and `docs/selection-flowchart.md` for effect sizes and
DOIs. History here is thus a caution against reading a coating as a
guarantee: the same product class can show benefit in pooled analyses and
null results in specific settings.

中文摘要：下一层是药理涂层。Vicryl Plus（聚乳酸羟基乙酸 910+三氯生）被业界
报道为首个获 FDA 许可的抗菌缝线（510(k) K022715），PDS Plus、Monocryl Plus
随之；本库均记三氯生敏感为禁忌。证据并不一致：WHO 指南所据 Meta 分析示
SSI 更低，FALCON 大型试验及结直肠、胸骨单项 RCT 为阴性，静脉取材 RCT 阳性
（见 `data/evidence.csv`）。涂层不等于保证。

Sources: FDA 510(k) K022715 record https://fda.innolitics.com/device/K022715 ;
Ethicon FDA-clearance reporting
https://infectioncontroltoday.com/view/ethicon-receives-fda-clearance-market-vicryl-plus-first-ever-antibacterial ;
WHO SSI guideline summary via Ethicon
http://ethicon.com/healthcare-professionals/our-company/news/triclosan-coated-sutures-now-recommended-by-world-health-organization ;
FALCON trial https://thelancet.com/journals/lancet/article/PIIS0140-6736(21)01548-8/fulltext

## 7. Barbed (knotless) sutures / 倒刺（免结）线

Barbed sutures attack a different weakness: the knot itself, described in a
2023 review as a localised high-stress concentration and the weakest point of
a suture line, with risks of slippage, breakage, inflammation and "spitting".
That review traces the concept from a first patent published in 1964
(John Alcamo, unidirectional projections) through a 1967 UK patent for a
bidirectional design (Alan McKenzie, GB 1091282-A) and later moulded-projection
and endoscopic designs, inspired — per the review — by porcupine quills.
Barbs self-anchor along the strand, distributing retention force and removing
knot tying; the review reports FDA approval/clearance milestones in the
mid-2000s (it states both 2005 for a first barbed wound-closure device and
2007 in a later section, so no single year is asserted here). Current
families in `data/sutures.csv` include Stratafix (barbed polydioxanone),
V-Loc 90/180, Quill and Filbloc, in absorbable and some non-absorbable
variants. Trade-offs recorded in `data/evidence.csv` include shorter closure
time in several meta-analyses, with more dehiscence/extrusion signals in
cosmetic-surgery pooling — again, setting-specific rather than universal.

中文摘要：倒刺线针对结本身——综述称结为应力集中与最弱点，易滑、易断、易
炎症"吐线"。概念始于 1964 年 Alcamo 单向倒刺专利、1967 年 McKenzie 双向
专利，灵感据称来自豪猪刺；倒刺沿线自锚、分散保持力、免打结。综述对 FDA
里程碑年份表述不一（2005/2007），本文不锁定单一年份。本库含 Stratafix、
V-Loc、Quill、Filbloc 等；证据示多项 Meta 分析关闭更快，整形汇总则有
裂开/排出信号（见 `data/evidence.csv`）。

Sources: Gowri & King, "A Review of Barbed Sutures — Evolution, Applications
and Clinical Significance", *Bioengineering* 2023,
https://pmc.ncbi.nlm.nih.gov/articles/PMC10135495/ ;
"The history of barbed sutures" https://pubmed.ncbi.nlm.nih.gov/24084875/

## 8. Modern directions: UHMWPE and bioactive / drug-eluting research / 现代方向

Two modern threads run in opposite directions: stronger permanent strands,
and sutures that do more than hold. Ultra-high-molecular-weight polyethylene
(UHMWPE) braided composite sutures (FiberWire/FiberTape in `data/sutures.csv`)
serve high-load orthopaedic soft-tissue repair where polyester or nylon
strength is limiting; the dataset records them as non-absorbable braided
multifilament/tape with brand-specific knot technique, sourced to the
manufacturer. At the research frontier, reviews describe bioactive and
drug-eluting sutures — coatings or fibres engineered to release
antimicrobial, anti-inflammatory or growth-factor payloads, including
hot-melt-extruded drug-eluting fibres — while noting these remain largely
investigational rather than standard catalogue items. That distinction
matters for this repository: UHMWPE products have IFUs and SKUs and belong in
`data/products.csv`; most bioactive claims belong in the evidence layer
(`data/evidence.csv`) until randomised clinical data and marketed product
codes exist. The long arc is consistent from linen to UHMWPE: each generation
trades one failure mode (infection, variable absorption, knot failure,
insufficient strength) for a new set of variables that must be measured,
labelled and recorded — which is what the tables in this repository attempt.

中文摘要：现代两线并行：一为更强永久线，UHMWPE 编织复合线（FiberWire/
FiberTape）用于高负荷骨科软组织修复，有 IFU 与 SKU，入产品表；二为生物活性/
载药缝线，涂层或纤维释放抗菌、抗炎或生长因子（含热熔挤出载药纤维），综述
示其多仍属研究阶段，应入证据层而非产品目录。自亚麻至 UHMWPE，每代以新变量
换旧失效模式，须测量、标注、记录——正是本库各表所为。

Sources: Arthrex FiberWire resources
https://arthrex.com/resources/LB1-000236-en-US/fiberwire-high-strength-orthopedic-sutures ;
"Drug-Eluting Sutures by Hot-Melt Extrusion: Current Trends and Future
Potentials" https://europepmc.org/article/MED/38005174 ;
"Suture materials — Current and emerging trends"
https://pubmed.ncbi.nlm.nih.gov/26860644/ ;
"Engineering and polymeric composition of drug-eluting suture: A review"
https://pubmed.ncbi.nlm.nih.gov/33830631/

## Timeline at a glance / 时间线一览

| Era | Milestone (as sourced above) |
|---|---|
| ~3000 BCE | Plant fibre / hair / tendon / wool suturing (Egyptian remains) |
| 1600 BCE (codified) | Edwin Smith papyrus: linen strips for a wound |
| ~500 BCE (review's dating) | Sushruta *Samhita*: sheep-intestine string suture |
| ~50 CE | Celsus *De Re Medicina*: braided suture, ligatures |
| 131–211 CE (review's dating) | Galen: gut string for tendons; silk recommended |
| 1510–1590 | Paré: ligature over boiling-oil cautery; linen/silk ligatures |
| 1867 | Lister antiseptic system; carbolic-acid suture preparation |
| 1881 | Lister chromic catgut |
| 1937 | USP suture-size standardisation |
| late 1950s | Gamma irradiation replaces liquid-tube packaging |
| 1962 | Polypropylene monofilament reported in *JAMA* |
| 1964 / 1967 | First barbed-suture patent / bidirectional barbed patent |
| 1972 | Dexon (PGA) synthetic absorbable, Davis & Geck |
| 2000s | Triclosan-coated family (Vicryl Plus 510(k) K022715); barbed devices reach market (review reports 2005/2007 milestones) |
| Current | UHMWPE composites in catalogues; bioactive/drug-eluting sutures mainly investigational |
