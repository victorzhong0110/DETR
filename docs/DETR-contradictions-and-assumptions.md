# 改进 DETR 目标检测算法的文献对读

**跨论文结论与两套隐含假设的对应关系**　·　2026 年 12 月 28 日　·　176 篇

**8 组对照出现了方向反转，另有 3 组名次改变。** 例如，同样在 DINO 上让分类分数参与监督，AP 可以下降 0.8，也可以上升 0.5。两篇论文对 IoU 权重和候选排序的处理不同。这样的分歧能限制隐含假设的适用范围。现有证据还不足以认定同一配置下复现失败。

[近两年重点](#recent) · [两套假设反查](#assumptions) · [35 项总表](#matrix) · [两份旧清单去向](#source-map) · [逐项证据](#evidence) · [排除和待核](#excluded) · [176 篇逐篇索引](#inventory)

|范围|本次处理|
|---|---|
|语料|[固定版书目](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/DETR-bibliography.md) 与 [176 份 PDF 清单](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/manifest.json)。R01–R56、S01–S30、N01–N90 均保留原编号。176 个 PDF 路径、文件大小均与清单相符。|
|覆盖|上一份冲突报告直接引用 21 篇。本轮复看这 21 篇，并筛查余下 155 篇。合计 109 篇读取仓库 PDF 并核对 SHA-256，65 篇经同题公开 PDF 或 HTML 核对正文，2 篇仅有摘要和正文索引片段。111 篇直接出现在证据说明中，其余 65 篇在排除项或逐篇索引注明角色。|
|合并|前次 ChatGPT 清单 C01–C13 与 DeepSeek 清单 DS01–DS12 合并为 23 个问题，再补充 Q24–Q35 共 12 项。另保留 6 组排除项。相同论文或相同原表可以解释多个问题，不能当作独立重复。|
|判定|8 组方向反转、3 组排序变化、14 组条件差异、4 组口径差异、3 组归因分歧、1 组引述核对、2 组文内对照。35 是问题数，不能表述成 35 次直接冲突。|
|限度|按干预、基线、指标和论文间的引用关系定向对读。未逐一枚举全部论文对，未逐页精读或复算所有表格。仅作书面文献核对，未设计或运行新实验。|

<a name="recent"></a>

## 2025–2026 年最影响原判断的证据

以清单的年份字段或出版信息任一落在 2025–2026 年为准，共 64 篇。其中 33 篇核对仓库版，29 篇核对公开正文，2 篇为索引级。前次已列其中 8 篇，本轮新覆盖 56 篇。年份字段命中 60 篇，另纳入 N40、N41、N42、S09。N62、N77 的预印本较早，年份字段仍在窗口内。年份口径仅用于决定复核范围，不将预印本标成已录用论文。

|对读|原先容易得出的结论|原表支持的范围|
|---|---|---|
|[Q15](#q15) N18 与 R53|查询数和查询位置只有一个起作用|一次固定检查点的对照中，改数量 +0.7、改排序 +0.4。另一个空间去重对照为 0。不同选择规则的结果可以共存。|
|[Q14](#q14) R32、R35 与 R36|切片和整图在同一基准得出相反结论|切片相对同分辨率整图可增益，面对更高分辨率整图则可能落后。原始指标和划分也不同。|
|[Q16](#q16) R31、N16 与 R37|更多浅层细节只会改善小目标|未增强的浅层特征可降低 AP，损失平衡、接入位置和 IoU 阈值均能改变方向。|
|[Q22](#q22) N11、N33 与 N73|后来的复现推翻了 Semi-DETR|在 N11 自己的 COCO 表中，50、100、150-shot 三个点的领先者依次改变。早期 SOTA 所用协议不同。|
|[Q27](#q27) N29、N30 与 S09|末层最好就可以直接蒸馏|教师质量、逐层目标与配对方式会限制增益。普通定位蒸馏的正文与表格方向不符。|
|[Q34](#q34) N19、N32 与 R31|一次消融可以得到模块的固定贡献|三个原表都能用四个条件算出同一加入项改变正负号，分别涉及骨干、蒸馏和高分辨率层。|

核心读法为**先在每篇的对照内做减法，再跨论文比较方向**。下文 AP、mAP 默认按原文百分制的点数书写，原表使用 0–1 时另行标注。APₛ 是小目标指标，AP50 与 AP75 对应不同 IoU 阈值。AR 是平均召回率。差值由显示值计算，舍入、训练波动和多次选择都可能影响小差异。方向不代表统计显著。

**缩写**　MQS 为混合查询选择，LFT 为 Look Forward Twice，NMS 为非极大值抑制，MIM 为掩码图像建模。QFL 与 VFL 分别是 Quality Focal Loss 与 Varifocal Loss。GT 指真实标注，IoU 指交并比。

<a name="assumptions"></a>

## 从隐含假设反查证据

H01–H12 沿用 [ChatGPT 先前的 12 条](https://github.com/victorzhong0110/DETR/blob/8f9a736b68f426e81efc1d1333f911b7da3878de/docs/DETR-主流方法的12个隐含假设与验证路径.md)，A1–A12 对应 [DeepSeek 独立提取的 12 条](https://github.com/victorzhong0110/DETR/blob/b4c61475011b830e516d542f2c55c619dbd79758/docs/DETR-implicit-assumptions-independent.md)。两套编号互相独立。N、S、R 均为论文号。表内链接表示该组证据限制或涉及这条假设，具体是直接反例还是间接提示见逐项说明。

### H 组 · 监督、匹配与查询

|编号|隐含前提|本次判断|对读编号|
|---|---|---|---|
|<a name="h01"></a>H01|漏标足够少，未匹配预测可以安全地接受负监督|受间接限制。伪标签的纯度与覆盖会冲突，尚不能估计闭集全监督的漏标率。|[Q22](#q22) [Q31](#q31)|
|<a name="h02"></a>H02|每个有效实例都能选出一个代表，其他相似预测可以被压低|训练时可以有多正例。最终保留一个代表仍是输出目标，重复抑制依赖实现。|[Q04](#q04) [Q09](#q09) [Q17](#q17) [Q24](#q24) [Q25](#q25)|
|<a name="h03"></a>H03|一个标注框及其几何误差，足以描述定位质量|几何表示与评价目标需分开。没有证据证明一个标注框就能覆盖全部合理边界。|[Q23](#q23) [Q26](#q26) [Q29](#q29)|
|<a name="h04"></a>H04|此刻最合适的匹配，也能产生有价值的学习信号|优化当前配对代价未必同时优化后续分类、定位或小目标学习。|[Q02](#q02) [Q07](#q07) [Q19](#q19) [Q24](#q24) [Q26](#q26) [Q30](#q30) [Q31](#q31) [Q35](#q35)|
|<a name="h05"></a>H05|匹配更稳定，意味着监督更一致|尚无孤立的因果结论。时间上的稳定、任务间的一致性和配对正确性要分开。|[Q02](#q02) [Q19](#q19) [Q26](#q26)|
|<a name="h06"></a>H06|给同一目标更多正监督，能帮助最终负责它的分支|有直接反例。标签落点、参数共享方式及监督质量决定主分支是否获益。|[Q09](#q09) [Q10](#q10) [Q13](#q13) [Q19](#q19) [Q21](#q21) [Q22](#q22) [Q24](#q24) [Q25](#q25) [Q27](#q27) [Q31](#q31) [Q34](#q34)|
|<a name="h07"></a>H07|查询数量足够时，大部分目标就有机会被独立表示|强单调性有反例。查询配额不等于独立命中的实例数，平均 AP 还可掩盖密集尾部。|[Q01](#q01) [Q15](#q15) [Q33](#q33)|
|<a name="h08"></a>H08|选择单个高质量候选，通常就能得到一组有用的候选|单框得分与集合价值不能互换。密度排序和空间去重有不同效果。|[Q01](#q01) [Q15](#q15) [Q17](#q17) [Q18](#q18) [Q19](#q19) [Q28](#q28) [Q29](#q29) [Q32](#q32) [Q33](#q33)|
|<a name="h09"></a>H09|已有证据足以判断下一步去哪儿采样、给谁追加计算|只在部分条件下成立。保留哪些信息、在哪一层行动、增量收益如何定义都重要。|[Q03](#q03) [Q11](#q11) [Q14](#q14) [Q15](#q15) [Q16](#q16) [Q18](#q18) [Q20](#q20) [Q32](#q32)|
|<a name="h10"></a>H10|最终层平均更准，因此可以为浅层提供可靠指导|个体层面的强命题有反例。末层总体最优仍允许前层给出更好的同目标预测。|[Q03](#q03) [Q10](#q10) [Q12](#q12) [Q27](#q27)|
|<a name="h11"></a>H11|同一类别下，不同图像和条件中的分数足以相互排序|依赖域、尺度和排序目标。分数更可靠不保证检测 AP 也提高。|[Q02](#q02) [Q04](#q04) [Q07](#q07) [Q23](#q23) [Q32](#q32) [Q35](#q35)|
|<a name="h12"></a>H12|总体 AP 上升能支持作者给出的机制解释|不能仅凭净增益作唯一机制归因。Q34 有三张原表的条件反转。|[Q05](#q05) [Q06](#q06) [Q08](#q08) [Q11](#q11) [Q13](#q13) [Q14](#q14) [Q16](#q16) [Q20](#q20) [Q21](#q21) [Q22](#q22) [Q28](#q28) [Q30](#q30) [Q34](#q34) [Q35](#q35)|

### A 组 · 观测、迁移与评测

|编号|隐含前提|本次判断|对读编号|
|---|---|---|---|
|<a name="a1"></a>A1|单一全局输入分辨率足够|受图像尺寸与可训练分辨率限制。|[Q14](#q14) [Q20](#q20)|
|<a name="a2"></a>A2|局部集中计算的边际收益为正且区域可由低代价线索估出|重看整体的收益与选区规则自己的增量不同。|[Q14](#q14) [Q20](#q20) [Q32](#q32)|
|<a name="a3"></a>A3|训练与推理时目标所见的像素尺寸分布一致|训练尺度与测试端放大不可互相替代。|[Q20](#q20)|
|<a name="a4"></a>A4|浅层高分辨率细节是净收益|原始浅层特征有负向对照。|[Q11](#q11) [Q16](#q16)|
|<a name="a5"></a>A5|尺度变化的统一解是可学的特征融合且同一规则跨图像泛化|只有限定证据，尚不能断言统一融合规则跨图最优。|[Q11](#q11) [Q16](#q16)|
|<a name="a6"></a>A6|token/候选位置的重要性可由当前层响应低成本估出|重要性依赖查询来源、层级与所用排序依据。|[Q01](#q01) [Q03](#q03) [Q15](#q15) [Q17](#q17) [Q18](#q18) [Q19](#q19) [Q28](#q28) [Q29](#q29) [Q32](#q32) [Q33](#q33)|
|<a name="a7"></a>A7|一对一二分匹配的最优对应就是最好的学习信号|替代匹配可行，硬匹配并非唯一选择。|[Q02](#q02) [Q07](#q07) [Q09](#q09) [Q19](#q19) [Q24](#q24) [Q26](#q26) [Q30](#q30) [Q31](#q31) [Q35](#q35)|
|<a name="a8"></a>A8|单标注框+类别足以定义目标，漏标歧义可忽略，mAP 反映可用性|标注完整性、边界歧义、评测可用性分别受限。|[Q22](#q22) [Q23](#q23) [Q26](#q26) [Q29](#q29) [Q31](#q31)|
|<a name="a9"></a>A9|额外监督、预训练、蒸馏的知识可迁移且辅助代价可移除|有正有负，训练收益与移除辅助结构的代价也需区分。|[Q09](#q09) [Q10](#q10) [Q11](#q11) [Q12](#q12) [Q13](#q13) [Q19](#q19) [Q21](#q21) [Q22](#q22) [Q24](#q24) [Q25](#q25) [Q27](#q27) [Q28](#q28) [Q31](#q31) [Q34](#q34)|
|<a name="a10"></a>A10|置信度分数同类内跨图像可比且高分候选边际价值更高|比较概率排序与追加计算效用时存在口径差异。|[Q01](#q01) [Q02](#q02) [Q04](#q04) [Q07](#q07) [Q15](#q15) [Q17](#q17) [Q23](#q23) [Q32](#q32) [Q33](#q33) [Q35](#q35)|
|<a name="a11"></a>A11|后处理与评测协议只是细节|NMS、阈值、数据划分和输出预算能改变排序。|[Q04](#q04) [Q08](#q08) [Q14](#q14) [Q16](#q16) [Q22](#q22) [Q23](#q23) [Q25](#q25) [Q33](#q33)|
|<a name="a12"></a>A12|单模块消融的 AP 变化可归因于其声称机制且跨设置可比|差异可能随参照组变化，不能仅凭跨表 AP 断言机制。|[Q03](#q03) [Q05](#q05) [Q06](#q06) [Q08](#q08) [Q12](#q12) [Q13](#q13) [Q15](#q15) [Q19](#q19) [Q21](#q21) [Q27](#q27) [Q28](#q28) [Q30](#q30) [Q34](#q34) [Q35](#q35)|

<a name="matrix"></a>

## 从冲突查假设

反转指同类改动的论文内差值异号，排序指方法或方案名次改变。条件包括效果趋零、操作范围不同或要同时改变多个因素。口径指指标、样本或统计量不同。归因表示机制解释有竞争但不互斥。引述与文内复核单列。

|对读|问题|性质|H 组|A 组|核对结果|
|---|---|---|---|---|---|
|[Q01](#q01)|混合查询选择的增益会反转|反转|[H08](#h08) [H07](#h07)|[A6](#a6) [A10](#a10)|同样先开 LFT，再加 MQS，N67 为 +0.4，N09 为 −0.5。|
|[Q02](#q02)|分类分数是否应参与自己的监督目标|反转|[H04](#h04) [H05](#h05) [H11](#h11)|[A7](#a7) [A10](#a10)|同为 DINO，置信度指数均为 0.25，N68 为 −0.8，S08 为 +0.5。|
|[Q03](#q03)|解码器从 2 层增至 6 层|反转|[H10](#h10) [H09](#h09)|[A6](#a6) [A12](#a12)|S12 为 −0.8，S04 为 +3.0。训练深度和推理截断另计。|
|[Q04](#q04)|末层补 NMS 的效果|反转|[H02](#h02) [H11](#h11)|[A11](#a11) [A10](#a10)|N68 为 +0.2，N09 为 −0.2，后者 AP50 同时上升。|
|[Q05](#q05)|加入 Transformer 编码器|反转|[H12](#h12)|[A12](#a12)|R17 为 +3.9，N84 短训 −2.3、长训 +0.9。|
|[Q06](#q06)|关闭 Dropout|反转|[H12](#h12)|[A12](#a12)|S06 和 N09 上升，N84 在 300 轮时下降 0.7。|
|[Q07](#q07)|质量焦点损失 QFL 能否直接迁移|反转|[H04](#h04) [H11](#h11)|[A7](#a7) [A10](#a10)|S16 在 ATSS 上 +0.7，S08 在 DINO 上 −1.4。|
|[Q08](#q08)|DINO 和 H-DETR 的小目标排名|排序|[H12](#h12)|[A11](#a11) [A12](#a12)|原表与 detrex 的 APₛ 差由 +0.8 变 −0.8，总 AP 名次未变。|
|[Q09](#q09)|一对多辅助监督能否共享参数|条件|[H06](#h06) [H02](#h02)|[A9](#a9) [A7](#a7)|S06 混合匹配 +1.7，N36 共享同一路线 −6.0，N56 给出预测头的中间对照。|
|[Q10](#q10)|特征蒸馏的正负收益|条件|[H06](#h06) [H10](#h10)|[A9](#a9)|S09 普通特征模仿 −0.1，N30 编码器蒸馏 +1.08。N14、N32 进一步限定位置。|
|[Q11](#q11)|解码器是否需要多尺度特征|条件|[H09](#h09) [H12](#h12)|[A4](#a4) [A5](#a5) [A9](#a9)|N74 的框 AP 提高 4.7，N67 在部分设置近乎持平。|
|[Q12](#q12)|末层平均更好与个体退化|口径|[H10](#h10)|[A9](#a9) [A12](#a12)|N66 的末层 AP 最高，同时有 51.4% 的末层真阳性曾在前层更好。|
|[Q13](#q13)|后文如何概括分层混合监督|引述|[H06](#h06) [H12](#h12)|[A9](#a9) [A12](#a12)|S06 相对同查询数基线三次均提升，相对分支方案才有一次下降。|
|[Q14](#q14)|切片是否胜过整图|条件|[H09](#h09) [H12](#h12)|[A1](#a1) [A2](#a2) [A11](#a11)|R32 用 AP50，R35 比较强整图基线，R36 显示被牺牲的尺度。|
|[Q15](#q15)|动态查询的收益来自数量还是排序|归因|[H07](#h07) [H08](#h08) [H09](#h09)|[A6](#a6) [A10](#a10) [A12](#a12)|R53 固定 K 换空间去重为 0，N18 固定 300 换密度排序为 +0.4。|
|[Q16](#q16)|小目标受分辨率还是细分类限制|口径|[H09](#h09) [H12](#h12)|[A4](#a4) [A5](#a5) [A11](#a11)|R37 增加 P2 对 AP50 为 −0.42，对 AP50–95 为 +0.74。N16 原始浅层和增强浅层也异号。|
|[Q17](#q17)|解码器自注意力主要在做什么|口径|[H02](#h02) [H08](#h08)|[A6](#a6) [A10](#a10)|N35 整体移除后的 AP 和 AR 降幅相差 4.3 点。N51 只破坏部分权重。|
|[Q18](#q18)|编码器只更新少量 token 的代价|条件|[H09](#h09) [H08](#h08)|[A6](#a6)|R23、N65 的 30% 先验查询结果同为 46.0。换可学习查询时损失扩大。|
|[Q19](#q19)|DETR 为什么收敛慢|归因|[H04](#h04) [H05](#h05) [H06](#h06) [H08](#h08)|[A6](#a6) [A7](#a7) [A9](#a9) [A12](#a12)|注意力、查询参数化、匹配、正例数量和初始化均有证据。|
|[Q20](#q20)|输入分辨率升降的方向|条件|[H09](#h09) [H12](#h12)|[A1](#a1) [A2](#a2) [A3](#a3)|R08 有逐帧降采样收益，R35 在给定计算量时偏向提高分辨率。|
|[Q21](#q21)|预训练是必要条件吗|条件|[H06](#h06) [H12](#h12)|[A9](#a9) [A12](#a12)|N13 简化预训练，N67 和 N12 报告特定预训练收益。|
|[Q22](#q22)|Semi-DETR 和 MixPL 的名次|排序|[H01](#h01) [H06](#h06) [H12](#h12)|[A8](#a8) [A9](#a9) [A11](#a11)|N11 同一张表中，两者在 COCO 的排名随标注量多次对调。|
|[Q23](#q23)|校准是否损害检测精度|口径|[H11](#h11) [H03](#h03)|[A8](#a8) [A10](#a10) [A11](#a11)|N23 表 4 并非严格无损。R44 的同一校准方法在不同检测器上正负皆有。|
|[Q24](#q24)|增加正例究竟帮谁|条件|[H06](#h06) [H02](#h02) [H04](#h04)|[A7](#a7) [A9](#a9)|S12 的密集分支一对五下降 5.8，N84 标签重复五次仍比基线高 1.9。|
|[Q25](#q25)|一对多加 NMS 何时领先|排序|[H02](#h02) [H06](#h06)|[A9](#a9) [A11](#a11)|S06 的优势由 +0.7 变 −1.2。N73 放宽免 NMS 条件后最高分也改变。|
|[Q26](#q26)|偏离匈牙利匹配后，谁受益|条件|[H04](#h04) [H05](#h05) [H03](#h03)|[A7](#a7) [A8](#a8)|N03 与 N07 总 AP 同向，小目标 AP 一升一降。|
|[Q27](#q27)|最后一层能否直接教前层|条件|[H10](#h10) [H06](#h06)|[A9](#a9) [A12](#a12)|S09 普通定位蒸馏 −0.1，N29 的教师修正作用于不同阶段时增益不同。|
|[Q28](#q28)|跨域增益能否覆盖每种天气|条件|[H12](#h12) [H08](#h08)|[A6](#a6) [A9](#a9) [A12](#a12)|N50 加 OCL 后白天雾景 −0.4、夜雨 +1.6，N48 的不同域也不同步。|
|[Q29](#q29)|几何信息越多越好吗|条件|[H03](#h03) [H08](#h08)|[A6](#a6) [A8](#a8)|S12 和 N24 中尺寸都有益，N24 的角度编码两次出现负增益。|
|[Q30](#q30)|提高分类权重后方向是否固定|文内|[H04](#h04) [H12](#h12)|[A7](#a7) [A12](#a12)|N78 同表中权重加倍，双阶段模型 −1.0，H-DETR +0.2，DINO +0.3。|
|[Q31](#q31)|更干净的伪标签是否一定更好|条件|[H01](#h01) [H04](#h04) [H06](#h06)|[A8](#a8) [A7](#a7) [A9](#a9)|N73 更高的伪标签精度对应更低的最终 mAP，N39 显示更换标注器的正收益。|
|[Q32](#q32)|高置信度能否指示追加计算的价值|归因|[H09](#h09) [H08](#h08) [H11](#h11)|[A2](#a2) [A6](#a6) [A10](#a10)|N55 改变路由位置即出现异号，R34 与 R36 直接考虑一次重看的增量。|
|[Q33](#q33)|更多查询能否持续提高 AP|条件|[H07](#h07) [H08](#h08)|[A6](#a6) [A10](#a10) [A11](#a11)|R52 固定查询 500→900 降 1.2，R53 为平台，N41 小幅上升。|
|[Q34](#q34)|同一模块有没有稳定的独立贡献|文内|[H12](#h12) [H06](#h06)|[A12](#a12) [A9](#a9)|N19、R31、N32 各自的原表都出现同一模块在不同基线上增益变号。|
|[Q35](#q35)|VFL 换到另一套 DETR 配方后为何变号|反转|[H04](#h04) [H11](#h11) [H12](#h12)|[A7](#a7) [A10](#a10) [A12](#a12)|S08 的 DINO 换用 VFL 为 −0.3，N53 表 5 对齐其余开关后为 +1.0 或 +0.9。|

<a name="source-map"></a>

## 两份既有冲突清单分别去了哪里

前次《DETR-跨论文实验结论冲突与原表核对》01–13 依原顺序对应 Q01–Q13。C12 关于自注意力的补充与 DS05 合到 Q17。C10 与 DS09 合到 Q10，C11 与 DS03 合到 Q11。DeepSeek 原编号 C01–C12 在这里加 DS 前缀，用来和前一份清单分开。原记录见 [报告](https://github.com/victorzhong0110/DETR/blob/de3845111a5f6e575e3baf432bef5592fb70f4d8/docs/DETR-contradictions.md) 与 [结构化清单](https://github.com/victorzhong0110/DETR/blob/de3845111a5f6e575e3baf432bef5592fb70f4d8/docs/DETR-contradictions.json)。以下沿用原分级供追溯，重新判断见右列。

|原编号|原分级|原问题|对应条目|复核后|
|---|---|---|---|---|
|DS01|A|切片推理是否有效 · 切片增益 vs 单次高分辨率|[Q14](#q14)|条件。分辨率上限、重叠和融合改变了局部追加计算的收益。|
|DS02|A|动态 query 的收益来源 · query 选择模块 vs 预算分配|[Q15](#q15)|归因。数量、空间去重和密度排序是不同的干预。DDQ 风格选择未增益不能外推到所有选择器。|
|DS03|B|解码器是否需要多尺度特征|[Q11](#q11)|条件。要分清骨干输出、解码器输入、RoI 采样与预训练。现有行没有隔离动态融合权重。|
|DS04|B|小目标瓶颈 · 加 P2 高分辨率头 vs 细粒度类别混淆（TT100K）|[Q16](#q16)|口径。浅层既携带细节也可能引入背景，分类粒度与定位阈值会改变收益。|
|DS05|B|解码器自注意力（SA）的作用 · 必不可少 vs 可消融|[Q17](#q17)|口径。容忍部分权重损伤与具备候选去重功能可以并存。|
|DS06|B|编码器 token 稀疏化 · 几乎不掉点 vs 显著掉点|[Q18](#q18)|条件。被保留位置的价值和解码器查询来源有关。稀疏率本身不是充分解释。|
|DS07|C|DETR 慢收敛的主要原因 · 五种归因并立|[Q19](#q19)|归因。同一训练曲线能由多种路径改善，尚不能按对最终 AP 的贡献排序根因。|
|DS08|B|分辨率方向 · 降低有时更好 vs 提高更划算|[Q20](#q20)|条件。单帧自适应、整套模型的分辨率和训练测试尺度错配各自改变比较对象。|
|DS09|B|蒸馏 · 普适增益 vs 无效甚至掉点|[Q10](#q10)|条件。辅助知识能否迁移取决于教师、表示层、损失与对齐。外部教师的结果只间接涉及自蒸馏。|
|DS10|B/C|预训练 · 不必要 vs 关键|[Q21](#q21)|条件。能用较低成本预训练达到好结果，无法界定额外预训练的边际收益。|
|DS11|B|半监督检测 SOTA 归属 · Semi-DETR 原文 vs 第三方 k-shot 复现|[Q22](#q22)|排序。标注采样单位和数据集限定了结论。早期论文没比较后来的对手。|
|DS12|B|置信度校准是否伤检测 mAP|[Q23](#q23)|口径。校准误差、同类跨图排序和定位可靠性度量不同，某一项改善不能替代其余两项。|

<a name="evidence"></a>

## 逐项证据与判断理由

正文编号可直接打开仓库中的固定版 PDF。公开文本与仓库文件可能存在版本差别，表号随核读版。每条的第一组 H 和 A 编号是最接近的前提，其余编号表示关联。

<a name="q01"></a>

### Q01　混合查询选择的增益会反转

**反转**　·　C01　·　[H08](#h08) [H07](#h07)　·　[A6](#a6) [A10](#a10)　·　[回总表](#matrix)

MQS 保留与图像相关的位置初始化，同时让内容查询保持可学习。下面比较各论文中引入 MQS 前后的相邻行。

|论文与原表|加 MQS 前的状态|关 → 开|变化|
|---|---|---:|---:|
|[S04](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S04.pdf) DINO 表 4 第 3–4 行|优化后的 DN-DETR，原用纯查询选择|46.5 → 47.0|+0.5|
|[S06](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S06.pdf) H-DETR 表 8|两阶段 Deformable DETR，扩大 FFN、关闭 Dropout，尚未加混合匹配|44.3 → 46.3|+2.0|
|[N67](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N67.pdf) Plain DETR 表 1|两阶段和 Look Forward Twice 已打开，未加混合匹配|34.8 → 35.2|+0.4|
|[N09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N09.pdf) MDS-DETR 表 6|已关闭 Dropout 并打开 Look Forward Twice|49.8 → 49.3|−0.5|

**最有信息量的一对是 [N67](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N67.pdf) 与 [N09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N09.pdf)。** 两者都在 Look Forward Twice 已打开时增加 MQS。[N09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N09.pdf) 让前几层做一对多预测，末层通过基于置信度排序的掩码抑制重复。作者推测，可学习查询携带的排序信息可能和动态排序冲突。原表不能单独确认原因。[N67](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N67.pdf) 的初步消融以 Swin-T 为骨干，[N09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N09.pdf) 的方法还改变了监督布局与重复抑制机制。

**原文勘误。** [N09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N09.pdf) 的正文写下降 0.4，表 6 显示 49.8 与 49.3。这里按显示值计 −0.5，未舍入数据未知。相同表格里 Look Forward Twice 的边际变化为 0.0，而 [S04](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S04.pdf) 表 4 为 +0.4，[S06](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S06.pdf) 表 8 为 +0.7，[N67](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N67.pdf) 表 1 为 +0.8。后者属于收益消失。

**补核。** [R51](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R51.pdf) Adaptive DETR 表 9 的纯选择与混合选择分别为 45.8、47.2，但参数量从 52M 变成 56M，计算量也从 188G 变成 201G。它支持方向，不宜作为等成本证据。反过来读内容初始化，[S12](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S12.pdf) 表 4 在已有二维密集参考点时补入图像内容查询，39.0 → 42.0。[N69](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N69.pdf) 表 3 从普通两阶段查询改为密集内容初始化，46.7 → 48.5。这两行都提醒我们，可学习内容与图像内容各有获益的场合。

[N54](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N54.pdf) 表 2 从基线 45.4 到 SACQ 和聚合的完整组合 46.9，多个组件累计生效，不能把 +1.5 当作 MQS 的单项效果。

**对假设的约束**　候选位置相同不保证内容初始化相同。单个高分候选能否组成互补集合，取决于内容编码与后续去重。

<a name="q02"></a>

### Q02　分类分数是否应参与自己的监督目标

**反转**　·　C02　·　[H04](#h04) [H05](#h05) [H11](#h11)　·　[A7](#a7) [A10](#a10)　·　[回总表](#matrix)

两篇都用 COCO、DINO、ResNet-50、12 轮训练做相关消融。设 s 为预测框与标注框的 IoU，p 为预测类别分数。

|论文|论文自己的对照|AP|变化|
|---|---|---:|---:|
|[N68](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N68.pdf) Stable Matching 表 7，模型 2 → 5|目标函数从 s 改为 $sp^{0.25}$|49.4 → 48.6|−0.8|
|[S08](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S08.pdf) Align-DETR 表 5，α 从 0 到 0.25|质量项从 s 改为 $s^{0.75}p^{0.25}$|50.0 → 50.5|+0.5|

**分歧集中在 p 如何进入监督。** [N68](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N68.pdf) 在这组对照中保留 s 的原指数，额外乘入置信度。[S08](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S08.pdf) 同时把 s 的指数降到 0.75，并将质量项用于候选排序和按名次衰减的软目标。两篇损失函数也不同。[N68](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N68.pdf) 表 7 为简洁省略了重标定函数，此处遵循原表记法。

取 s=0.8、p=0.2，乘积项约为 0.535，几何加权项约为 0.566。这只是进入后续变换之前的数值。若 p=s，几何加权仍为 s，直接相乘则成为 $s^{1.25}$。**相同的置信度指数并不保证相同的监督强度。**

[S08](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S08.pdf) 的 α 继续增至 0.5、0.75，AP 又降为 49.2、47.6。因此两篇共同排除了“置信度权重越大越好”。目前有分歧的是弱反馈能否带来净收益。

[N71](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N71.pdf) 表 3 将完整解码器拆分为两个分支，41.7 → 42.2。只拆交叉注意力则达到 43.1。分开提取分类与定位信息也可能有用，这与损失中是否混合两类分数属于不同环节。

**对假设的约束**　p 进入训练目标的方式不同，不能用一次升降证明匹配稳定性或分数校准已经改善。

<a name="q03"></a>

### Q03　解码器从 2 层增至 6 层

**反转**　·　C03　·　[H10](#h10) [H09](#h09)　·　[A6](#a6) [A12](#a12)　·　[回总表](#matrix)

|论文|模型与训练|2 层|6 层|变化|
|---|---|---:|---:|---:|
|[S12](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S12.pdf) Efficient DETR 表 7|密集候选先验，默认 3 层编码器，36 轮|44.9|44.1|−0.8|
|[S04](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S04.pdf) DINO 附录表 6|固定 6 层编码器，12 轮，100 个不含负样本的 DN 查询|44.4|47.4|+3.0|

两篇都改变了训练时的解码器深度。[S12](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S12.pdf) 的 1、2、3、6 层分别得到 44.2、44.9、44.7、44.1。[S04](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S04.pdf) 的 2、4、6 层依次得到 44.4、46.0、47.4。两条曲线形状不同。候选起点、编码器深度和训练日程都可能影响还需多少次精炼。

[N72](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N72.pdf) RefineBox 表 4b 另有一个边界。DAB-DETR-ResNet-50 训练 12 轮，6 层加至 12 层从 35.9 降至 35.1。改用专门的框精炼模块得到 39.2。这不能用来反驳 DINO 在 2–6 层区间的增益。

**补核。** [N13](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N13.pdf) Le-DETR 表 4 统一训练 6 层，推理时从第 5 层改读第 6 层，M 为 52.9 → 52.9，L 为 54.2 → 54.3，X 为 54.9 → 55.1。[N12](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N12.pdf) RF-DETR 表 5 在其配置链中从 3 层加到 4 层为 54.3 → 54.6。截断既有模型和训练不同深度的模型不能作为同一条深度曲线。

[N88](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N88.pdf) 图 3 报告 6 层减至 1 层，ResNet-50、ResNet-101 分别损失 17.8、18.3 mAP 点。该结果包含最后一层到单层的跨度，不能当成 2 层到 6 层的反向重复。

**对假设的约束**　更深是否有益依赖起点。深度对照只间接涉及末层作为教师的可靠性。

<a name="q04"></a>

### Q04　末层补 NMS 的效果

**反转**　·　C04　·　[H02](#h02) [H11](#h11)　·　[A11](#a11) [A10](#a10)　·　[回总表](#matrix)

|论文|末层、评测设置|同模型变化|
|---|---|---|
|[R17](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R17.pdf) 原始 DETR 图 4 与正文|长日程基线，NMS 阈值 0.7|末层总体 AP 略降，AP50 略升，原图未给精确差值|
|[N78](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N78.pdf) detrex 表 5|DETR，500 轮，阈值 0.8|42.0 → 42.1，+0.1|
|[N68](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N68.pdf) Stable Matching 表 6|DINO，阈值 0.8|49.0 → 49.2，+0.2|
|[N09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N09.pdf) MDS-DETR 表 7|第 6 层，一对一监督|49.8 → 49.6，−0.2，AP50 却从 67.1 升到 67.4|

[R17](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R17.pdf) 与 [N78](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N78.pdf) 比较的是同名 DETR，阈值不同，也未确认使用相同检查点。[N09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N09.pdf) 第 5 层一对多输出加 NMS 从 11.4 升到 49.7，切换为第 6 层一对一输出后增益反转。**不依赖 NMS 即可推理，与外加 NMS 后某个指标仍能小幅上升，可以同时成立。**

[N09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N09.pdf) 表 4 基线 47.7、对角线不遮蔽 48.0、完整方法 49.8，分别相差 +2.1 与 +1.8。该表只用于核对去重机制的参照组，外加 NMS 的效果以表 7 为准。

**对假设的约束**　一对一训练并不保证输出分数对所有重复框和 IoU 阈值都已排好序。

<a name="q05"></a>

### Q05　加入 Transformer 编码器

**反转**　·　C05　·　[H12](#h12)　·　[A12](#a12)　·　[回总表](#matrix)

[R17](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R17.pdf) 表 2 在 COCO 上比较 0、3、6、12 层编码器，AP 为 36.7、40.1、40.6、41.6。0 到 6 层为 +3.9。

[N84](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N84.pdf) *Towards Data-Efficient Detection Transformers* 表 1 从 Sparse R-CNN 逐步改造成 DETR。在 Cityscapes 上，Net2 → Net3 增加编码器，50 轮从 23.3 降至 21.0，300 轮从 26.6 升至 27.5。**同一论文中的两套日程已足以使方向反转。** 这两套日程还改变了降学习率时点，且 Net2 并非原始 DETR。不能把跨文献差异全部归因于样本量。

**对假设的约束**　同一结构变化的效应依赖训练日程，结构本身不足以解释净差。

<a name="q06"></a>

### Q06　关闭 Dropout

**反转**　·　C06　·　[H12](#h12)　·　[A12](#a12)　·　[回总表](#matrix)

[S06](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S06.pdf) 表 8 在两阶段 Deformable DETR 中把 Transformer Dropout 设为 0，43.7 → 44.3。[N09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N09.pdf) 表 6 同一类改动为 49.0 → 49.8。

[N84](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N84.pdf) 表 1 的原始方向是“加入解码器 Dropout”。为统一方向，反向读取 Net5 → Net4。关闭后，50 轮从 16.7 到 18.1，300 轮从 26.1 到 25.4。该论文只改解码器相关位置。它支持“训练日程能改变正则化的净效果”，尚不能推出长训时所有 DETR 都应打开 Dropout。

**对假设的约束**　作用部位和观察窗口两项都影响归因。

<a name="q07"></a>

### Q07　质量焦点损失 QFL 能否直接迁移

**反转**　·　C07　·　[H04](#h04) [H11](#h11)　·　[A7](#a7) [A10](#a10)　·　[回总表](#matrix)

[S16](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S16.pdf) *Generalized Focal Loss* 表 3 在 ATSS 上关闭 DFL，只增加 QFL，39.2 → 39.9。[S08](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S08.pdf) §4.2.1、表 3 在 DINO 上把 Focal Loss 换成 QFL，49.0 → 47.6。该表中的 VFL 也只有 48.7。

这是跨检测范式的迁移反转。正例分配与输出表示不同。[S08](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S08.pdf) 的 Align Loss 又达到 50.5，说明不能将 QFL 在此处表现不佳扩大为“引入定位质量一定无效”。

**补核。** [N59](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N59.pdf) OD-DETR 表 2 的基础模型为 45.4，表 3 的 QFL w/o MD 为 45.8，QFL MD 为 46.4。两表合读提供了 DETR 内部的正向线索。由于表 3 重点比较分类匹配蒸馏，跨表的 +0.4 仅作旁证，不能把 46.4 相对 45.4 的全部增量记给 QFL。

**对假设的约束**　IoU 有信息和把它写入当前分类目标能改善学习，是两个命题。

<a name="q08"></a>

### Q08　DINO 和 H-DETR 的小目标排名

**排序**　·　C08　·　[H12](#h12)　·　[A11](#a11) [A12](#a12)　·　[回总表](#matrix)

两组都是 COCO val2017、ResNet-50、12 轮，DINO 取 4 尺度版本。原论文与 detrex 采用各自实现和训练设置。

|来源|DINO 总 AP|H-DETR 总 AP|DINO 小目标 AP|H-DETR 小目标 AP|小目标差值，DINO 减 H-DETR|
|---|---:|---:|---:|---:|---:|
|[S04](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S04.pdf) 表 1 与 [S06](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S06.pdf) 表 1，另见 [N68](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N68.pdf) 表 2 汇总|49.0|48.7|32.0|31.2|+0.8|
|[N78](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N78.pdf) detrex 表 2|49.7|49.1|31.4|32.2|−0.8|

[N78](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N78.pdf) 表 6 仅改变 DINO 冻结的骨干阶段数，小目标 AP 即从 31.4 变到 32.9，总 AP 则从 49.7 变到 49.4。这说明指标对训练设置很敏感，不能据此锁定排名反转的唯一原因。原论文的查询数量也不相等。**用总 AP 排名代替小目标排名，或把混合实现的排行榜当成架构结论，都会遗漏这组反例。**

还有同向警示。[S04](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S04.pdf) 表 4 添加 LFT 后总 AP 为 47.0 → 47.4，APₛ 为 31.1 → 29.9。[N01](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N01.pdf) PaQ-DETR 表 6 只开动态查询时为 51.4 / 35.3，同时开质量感知分配后为 51.9 / 35.1，前者是总 AP，后者是 APₛ。两组都出现全局改善与局部回退。

**对假设的约束**　实现、冻结设置和评价子集会改变方法排序。

<a name="q09"></a>

### Q09　一对多辅助监督能否共享参数

**条件**　·　C09　·　[H06](#h06) [H02](#h02)　·　[A9](#a9) [A7](#a7)　·　[回总表](#matrix)

[S06](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S06.pdf) H-DETR 表 8 在已加 MQS 和 LFT 的基线上开启混合匹配，47.0 → 48.7。表 12 全部共享的方案为 48.7，分离解码器和预测头后是 48.3，全部分离后为 47.3。

[N36](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N36.pdf) Mr. DETR 表 1 的一对一主路线为 47.6。直接把两种任务放在完全共享的同一路线，主路线只剩 41.6。分开自注意力达到 49.7，分开前馈层达到 49.6。[N43](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N43.pdf) RT-DETRv3 表 4 也显示，只增加 Transformer 一对多分支可使 46.5 升到 47.5。

**关键区别在于谁接收标签。** [S06](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S06.pdf) §3.2.1 使用两组查询，并用注意力掩码隔开。[N36](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N36.pdf) 表 1 的 Share All 是一条路线，同一预测可能同时收到正负标签。前者共享参数，却区分查询。后者还共享了产生预测的路线。直接写“共享参数会造成负迁移”会错过这个区别。

**补核。** [N56](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N56.pdf) MS-DETR 表 5 在同一 CA → SA → FFN 顺序下，把一对多监督由 FFN 输出移到交叉注意力内部输出，47.1 → 47.6。表 6 中框头和分类头都不共享为 47.2，仅共享分类头为 47.0，仅共享框头为 47.4，两头共享为 47.6。共享哪部分和监督落在哪里可以分别改变结果。

**对假设的约束**　参数、前向路线、接收标签的预测单元是三种不同的共享对象。

<a name="q10"></a>

### Q10　特征蒸馏的正负收益

**条件**　·　C10 · DS09　·　[H06](#h06) [H10](#h10)　·　[A9](#a9)　·　[回总表](#matrix)

* [S09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S09.pdf) D-FINE 表 5 的普通特征模仿为 53.0 → 52.9，Logit Mimicking 为 53.0 → 52.6。
* [N30](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N30.pdf) TAED 表 3 使用 D-FINE-X† 教师和按 DEIM 配方训练的 D-FINE-L 学生，仅加入编码器特征蒸馏，54.70 → 55.78。教师有 Objects365 预训练。
* [N44](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N44.pdf) RT-DETRv4 表 3 固定 DEIM-L，对齐骨干 S3、S4、S5 三层时为 53.8 → 53.7，仅对齐 AIFI 输出时则是 53.8 → 54.3。

不同教师、特征位置和损失不能混成一个干预。[N44](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N44.pdf) 在同篇内改变注入位置便能复现符号差异。由此能限定 [S09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S09.pdf) 负结果的适用范围，不能直接将 +1.08 与 −0.1 的差归功于某个模块。

**补核 DS09。** [N14](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N14.pdf) H²-DETR 表 5 无蒸馏 51.1，只蒸馏 S3 为 55.4，加入 S2 为 55.6，再加 S1 为 56.0。[N32](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N32.pdf) CLoCKDistill 表 5 在 KITTI 上得到无蒸馏 56.1、仅 FPN 57.4、仅编码器记忆 59.9、FPN 加记忆 58.1。后一个对照说明，同样加入 FPN 蒸馏，单用提高 1.3，已有记忆蒸馏时反降 1.8。[N79](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N79.pdf) DETRDistill 表 2 同一 42.3 基线上，式 6 为 41.9，式 8 为 43.5。完整方法的正增益与某种普通模仿的负增益可以同时成立。[N63](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N63.pdf) 与 [N64](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N64.pdf) 的查询对齐证据见 Q27。

**对假设的约束**　辅助知识能否迁移取决于教师、表示层、损失与对齐。外部教师的结果只间接涉及自蒸馏。

<a name="q11"></a>

### Q11　解码器是否需要多尺度特征

**条件**　·　C11 · DS03　·　[H09](#h09) [H12](#h12)　·　[A4](#a4) [A5](#a5) [A9](#a9)　·　[回总表](#matrix)

[N84](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N84.pdf) 表 4 固定 RoI 分辨率为 4，在 Cityscapes 上从 1 个特征层增加到 3 个，20.4 → 26.8。[N67](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N67.pdf) 表 5b、5c 固定解码器接收 P4，在 COCO 上将骨干输出从只用 C5 改为 C3/C4/C5，监督式预训练时为 48.0 → 49.6，掩码图像建模预训练时为 50.9 → 51.0。

差别涉及向 RoI 提供几个层级、向解码器提供什么、采用哪种预训练。就上述行而言，加多尺度的差值均为正。标题中的“不需要”应理解为单尺度也可获得接近的成绩。**这里没有证据说明多尺度必然有害。**

**补核 DS03。** [N74](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N74.pdf) Mask DINO 表 10 在 50 轮设置下，解码器输入 1/8 单尺度、3 尺度、4 尺度，框 AP 为 45.8、50.5、50.5，掩码 AP 为 45.1、45.8、46.0。[N67](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N67.pdf) 表 5 固定 C3–C5 骨干，比较解码器只读 P3 与读 P3–P5，无 MIM 时 49.7 → 49.6，有 MIM 时 50.9 → 51.1。**这组直接改解码器输入的数值与上一段固定 P4 的数值回答不同问题。** 差至 0.1 的一行只说明在表格精度下接近平局。[N16](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N16.pdf) 对浅层原始特征的负结果见 Q16。

[R15](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R15.pdf) 表 5 的 RetinaNet 加 ASFF，在 ResNet-50、ResNet-101 上分别为 35.9 → 37.4、39.1 → 40.1。它比较加入 ASFF 的整套变化。与 [N67](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N67.pdf)、[N74](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N74.pdf) 所问的解码器层级数量不同。

**对假设的约束**　要分清骨干输出、解码器输入、RoI 采样与预训练。现有行没有隔离动态融合权重。

<a name="q12"></a>

### Q12　末层平均更好与个体退化

**口径**　·　C12　·　[H10](#h10)　·　[A9](#a9) [A12](#a12)　·　[回总表](#matrix)

[R18](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R18.pdf) 表 1 加迭代框精炼使 Deformable DETR 从 43.8 提高到 45.4。[S09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S09.pdf) 图 3 让末层定位分布指导较浅层。[N66](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N66.pdf) SQR 表 1 则给出了同一模型的逐层结果，Deformable DETR 第 1 至 6 层 AP 从 38.4 增至 44.5，第 5 层已有 44.4。

但 [N66](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N66.pdf) 表 2 在 IoU > 0.50 条件下报告 51.4% 的 TP fading rate。其分母是最后一层仍然正确的预测，检查同一查询在前五层是否曾对同一目标同时取得更高 IoU 和更高类别分数。**51.4% 不代表一半目标在最后一层消失。** 平均 AP 提升与部分目标早先更准可以同时成立。

**对假设的约束**　集合平均表现不能保证对每个实例都提供最好的监督。

<a name="q13"></a>

### Q13　后文如何概括分层混合监督

**引述**　·　C13　·　[H06](#h06) [H12](#h12)　·　[A9](#a9) [A12](#a12)　·　[回总表](#matrix)

[N09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N09.pdf) 第 1–2 页在介绍先一对多、后一对一的监督布局时，将这种布局描述为会出现性能下降，并引用其参考文献第 2 条，即 [S06](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S06.pdf)。回到 [S06](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S06.pdf) 表 6，可直接核对三种训练日程。

|COCO 验证集，AP|12 轮|24 轮|36 轮|
|---|---:|---:|---:|
|Deformable DETR†，训练和评测均使用 1800 个查询|44.1|46.6|47.1|
|Hybrid-Layer†，前 4 层一对多、后 2 层一对一|45.6|47.9|48.0|
|分层方案减同查询数基线|**+1.5**|**+1.3**|**+0.9**|
|Hybrid-Branch，分支方案|45.9|47.6|48.0|
|分层方案减分支方案|−0.3|+0.3|0.0|

相对相同查询数和轮数的基线，分层方案三次都提高 AP。相对分支方案，只有 12 轮较低。**同查询数也不保证同等成本。** 表中分层方案平均每轮 100 分钟，同查询数基线 75 分钟，分支方案 80 分钟。原文有理由从训练与推理效率推荐分支方案，但该表支持不了“分层监督普遍降低检测精度”。这也不能据以断言 [N09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N09.pdf) 自身的掩码方法无效。

**对假设的约束**　改变参照组就改变了结论，不能混用精度、训练成本和部署成本。

<a name="q14"></a>

### Q14　切片是否胜过整图

**条件**　·　DS01　·　[H09](#h09) [H12](#h12)　·　[A1](#a1) [A2](#a2) [A11](#a11)　·　[回总表](#matrix)

**原来列为强冲突，复核后降为条件差异。** [R32](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R32.pdf) SAHI 表 1 的列名是 VisDrone19 test-dev 的 AP50。由整图 FI 换成 SAHI + FI + PO，FCOS 为 25.8 → 31.0，VFNet 为 28.8 → 33.9，TOOD 为 29.4 → 34.7。第一项按行相减是 **+5.2**，论文摘要及 DS01 转述的 +6.8 不能由这一对行复算。仅用切片和重叠的 FCOS 为 29.0。切片微调 SF 另有训练变化。

|[R35](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R35.pdf)，YOLOv10s，VisDrone 验证集|整图|加切片和框融合|变化|
|---|---:|---:|---:|
|表 1，1280|33.66|35.00|+1.34|
|表 2，2048|38.47|38.85|+0.38|
|跨基线，整图 2048 对切片 1280|38.47|35.00|−3.47|

最后一行回答的是两套部署方案谁更好。表 2 同一 2048 设置的 test-dev 却是 33.48 → 33.25，换 SCAHI 为 34.53。DOTA 上作者报告 SCAHI 超过最优整图 4.3–5.6 **mAP50**。[R34](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R34.pdf) 摘要的 VisDrone +3.28 指相对 YOLO11n-640 的选择性重看，指标为 mAP50–95。

[R36](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R36.pdf) GRAIN 表 12 在冻结的 RF-DETR-S、COCO val2017 下，整图、SAHI、GRAIN（B=4）的 APₛ 分别为 31.61、30.93、42.03，APₗ 为 73.00、56.22、72.55。后两者均为 5 次调用。只读小目标一列会漏掉大目标损失，等调用次数也不保证等延迟。

**对假设的约束**　分辨率上限、重叠和融合改变了局部追加计算的收益。

<a name="q15"></a>

### Q15　动态查询的收益来自数量还是排序

**归因**　·　DS02　·　[H07](#h07) [H08](#h08) [H09](#h09)　·　[A6](#a6) [A10](#a10) [A12](#a12)　·　[回总表](#matrix)

**最能区分两种解释的是 [N18](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N18.pdf) 附录表 S9。** DAMoE-DETR 在 AI-TOD-v2 test 使用同一已训练检查点，只改变推理时的查询数量与排序。

|查询预算|视觉分排序|视觉与密度联合排序|换排序的差值|
|---|---:|---:|---:|
|固定 300|33.4|33.8|+0.4|
|动态|34.1|34.5|+0.4|
|换预算的差值|+0.7|+0.7|按显示精度两差相同|

[R53](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R53.pdf) 附录 A 表 7 让 D-FINE-L 分别训练，固定查询数后把 Top-K 换成空间互异的 DDQ 风格初始化。AI-TOD-v2 的 K=600 两者均 35.2，VisDrone 的 K=400 两者均 29.6。两文换用的**排序规则不同**，训练和推理控制方式也不同。[N69](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N69.pdf) 表 3 将 DQS 放在精炼阶段，50.0 → 50.7，作用位置也超出仅做初始化的范围。

[R53](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R53.pdf) 表 1 的 Dome-DETR-L 全部开启为 35.1 / 29.3，分别单关 Mask 或 NMS 均持平，**仅关 Split 为 32.7 / 28.9**。DS02 所列 32.8 / 29.2 同时关闭了 Split 和 NMS。去掉这些操作后查询数也会变化。总 AP 持平不能抹去文中分密度子集的差异。

[R24](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R24.pdf) 表 5 的 25.9 → 30.2 同时启用计数、动态查询和特征增强。在已有计数及特征增强时再开动态查询是 29.1 → 30.2。表 6 在每图 101–500 个实例且两边均用 900 查询时仍有 31.6 → 33.7，是整套方法的差值。[R52](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R52.pdf) 表 8 也同时改变数量和空间分布。[N46](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N46.pdf) 表 III 属于 CQ3D 的密度组件消融。三者都不能单独证明某种排序更优。

[N75](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N75.pdf) 表 3 的旋转检测另给一个成本边界，打开 Dynamic-Q 后 mAP 为 74.66 → 74.57，GFLOPs 211.44 → 197.63。相对静态方案节约计算并未伴随可见的精度上升。

**对假设的约束**　数量、空间去重和密度排序能够分别起作用。DDQ 风格选择未增益不能外推到所有选择器。

<a name="q16"></a>

### Q16　小目标受分辨率还是细分类限制

**口径**　·　DS04　·　[H09](#h09) [H12](#h12)　·　[A4](#a4) [A5](#a5) [A11](#a11)　·　[回总表](#matrix)

[R31](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R31.pdf) QueryDet 表 3 本身就限制了“提升分辨率必然有利”的读法。COCO mini-val 仅加高分辨率层，37.46 → 36.10（−1.36）。已有跨层损失再平衡时，37.66 → 38.11（+0.45）。同一篇中，APₛ 的对应变化是 22.64 → 21.94 和 22.03 → 23.06。

[N16](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N16.pdf) ReDHF 表 3 从 32.1 出发，在 CSDF 使用原始 C1 为 31.1，改用语义增强后的 P1 为 32.7。若改在 FSQI 使用原始 C1，结果又是 32.5。表 5 的细节只注入 P2 为 33.5，扩到 P2–P5 为 32.4。[N17](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N17.pdf) 表 V 在 MAR20 上固定轴向池化，将细节从前两层改到后两层为 62.35 → 62.73。

|[R37](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R37.pdf) 表 2，TT100K，3 个种子|不开 P2|开 P2|变化|
|---|---:|---:|---:|
|45 细类 mAP50|73.15 ± 0.60|72.73 ± 0.99|−0.42|
|45 细类 mAP50–95|54.30 ± 0.52|55.04 ± 0.46|+0.74|
|3 粗类 mAP50|88.72 ± 0.26|89.66 ± 0.08|+0.94|
|3 粗类 mAP50–95|62.35 ± 0.21|63.90 ± 0.16|+1.55|

合并类别会改变判对条件。不能把 3 类与 45 类的绝对差都记给网络。[R22](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R22.pdf) 表 2 也有阈值差异，TS-1 → TS-2 的 mAP50 为 0.844 → 0.841，mAP50–95 为 0.554 → 0.568。保留其原始 0–1 刻度。

[R21](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R21.pdf) 表 2 的 RT-DETR → 首个 +AFF 行，总 AP 50.7 → 50.8，AP75 52.6 → 50.5，APₛ 17.6 → 18.2。该表最后两行标签均写 +AFF，正文又区分 +AFF 与 +all，故只读明确的第一行增量。[N18](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N18.pdf) 附表 S8 的静态多核混合为 33.6、动态完整方法 34.5，静态对照还关闭 Top-2 截断和相应指导、均衡目标，参数量减少 2.62M。这也不等于只改跨尺度融合权重。

**对假设的约束**　浅层既携带细节也可能引入背景，分类粒度与定位阈值会改变收益。

<a name="q17"></a>

### Q17　解码器自注意力主要在做什么

**口径**　·　C12 旁证 · DS05　·　[H02](#h02) [H08](#h08)　·　[A6](#a6) [A10](#a10)　·　[回总表](#matrix)

[N35](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N35.pdf) DS-Det 表 2 去掉完整自注意力后，DINO 的 AP 49.0 → 44.1，AR 72.7 → 72.1。这个差别符合“自注意力主要减少误检”的解释，单靠两项指标还不能把全部差值归给重复框。[N51](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N51.pdf) §3–5 在训练后将部分投影权重随机置零，分类与回归分别使用 F1、平均 GIoU。其结果衡量对局部损伤的耐受性，不能和完整移除的 AP 损失相减。

[N02](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N02.pdf) 表 III 在 Deformable-DETR++ 上把两种交互分开，基线 46.8，仅抑制路线 47.8，仅委派路线 47.2，同时开启 48.1。[N34](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N34.pdf) 表 5 从 51.1 加关系建模到 52.0，再加渐进关系为 52.3。增强某类交互有效，不等于原有每个头或权重都不可替代。

[N35](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N35.pdf) 同表还给出了可变查询的近邻对照。Binary 为 46.8，Binary-NMS 为 47.5，Binary-SA 为 49.1。两种重复抑制方案未达相同结果，不能把自注意力的所有作用归结为外部 NMS。

**对假设的约束**　容忍部分权重损伤与具备候选去重功能可以并存。

<a name="q18"></a>

### Q18　编码器只更新少量 token 的代价

**条件**　·　DS06　·　[H09](#h09) [H08](#h08)　·　[A6](#a6)　·　[回总表](#matrix)

[R23](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R23.pdf) Sparse DETR 表 1 的 10% 与早期 Deformable DETR 对比包含其他配方变化。表 1 对原始 43.9 基线看是增加 1.4，对同表带 Top-k 和框精炼的 46.0 基线则低 0.7。固定在表 3 的 ResNet-50 体系，更新全部位置为 46.3，DAM 保留 10%、30%、50% 分别为 45.3、46.0、46.3，随机保留 30% 为 44.0。单看 10% 相对本体系全量就已低 1.0 点。

|[N65](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N65.pdf) Focus-DETR 表 3，保留 30%|全量|Sparse|变化|Focus|
|---|---:|---:|---:|---:|
|Deformable DETR，编码器选取先验|46.2|46.0|−0.2|46.6|
|Deformable DETR，可学习查询|45.4|43.5|−1.9|45.2|
|DN-Deformable DETR，可学习查询|48.6|47.4|−1.2|48.5|
|DINO，混合查询|50.9|48.2|−2.7|50.4|

因此两篇最接近的结果恰好一致，不能据此断言后一篇推翻前一篇。[N52](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N52.pdf) 图 1 对尺度偏差的分析解释了为何还要区分保留哪些目标。

**对假设的约束**　被保留位置的价值和解码器查询来源有关。稀疏率本身不是充分解释。

<a name="q19"></a>

### Q19　DETR 为什么收敛慢

**归因**　·　DS07　·　[H04](#h04) [H05](#h05) [H06](#h06) [H08](#h08)　·　[A6](#a6) [A7](#a7) [A9](#a9) [A12](#a12)　·　[回总表](#matrix)

|归因|直接证据|结论边界|
|---|---|---|
|交叉注意力难学|[N90](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N90.pdf) 的交叉注意力分析，[S01](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S01.pdf) 的条件空间查询和收敛曲线|同时改变空间定位先验与内容依赖|
|位置表达不能随层更新|[S02](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S02.pdf) 图 1 与动态锚框，[S11](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S11.pdf) 的锚点查询|位置表达也会改变候选起点和匹配|
|早期分配不稳定|[S03](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S03.pdf) 的不稳定性指标及去噪，[N59](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N59.pdf) 图 1 的 EMA 与在线匹配曲线|稳定性与新增监督同步变化|
|正例不足|[S05](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S05.pdf) 分组、[S06](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S06.pdf) 表 8–10、[S07](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S07.pdf) 协同监督、[N43](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N43.pdf) 表 4|正例数量、质量和训练计算共同改变|
|容器初始化较差|[S12](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S12.pdf) 表 3–4、[N69](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N69.pdf) 表 3|改善起点可减少迭代需求，见 Q01 和 Q03|

[S03](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S03.pdf) 关注随训练变化的对应，[N68](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N68.pdf) 还强调分类与定位的一致性。连续两次选到同一候选和该候选确实有用是两个判断。没有证据表明上述解释互斥，也不能把各文声称的加速倍数直接排序。

**对假设的约束**　同一训练曲线能由多种路径改善，尚不能按对最终 AP 的贡献排序根因。

<a name="q20"></a>

### Q20　输入分辨率升降的方向

**条件**　·　DS08　·　[H09](#h09) [H12](#h12)　·　[A1](#a1) [A2](#a2) [A3](#a3)　·　[回总表](#matrix)

[R08](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R08.pdf) AdaScale 观察到部分视频帧下采样后更准，整套策略在 ImageNet VID 和 mini YouTube-BoundingBoxes 上分别提高 1.3、2.7 个 mAP 点。[R06](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R06.pdf) 讨论的是逐图分类。[R14](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R14.pdf) SNIP 表 2 通过按尺度选择参与训练的实例处理尺度差异。[R16](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R16.pdf) 图像分类的训练与测试裁剪差异只作机制背景。

[R35](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R35.pdf) 表 1–2 给出不同条件。VisDrone 上 YOLOv10s 整图 1280 → 2048 的验证 AP 为 33.66 → 38.47，再到 2560 为 39.51。[N12](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N12.pdf) 表 5 在 RF-DETR 的配置链里将 640 降至 576，AP 54.4 → 53.6，延迟 4.7 → 4.0 ms。逐帧挑选适合缩小的样本与对所有图统一缩小可以给出不同结果。

[R33](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R33.pdf) 表 3 将密度裁剪分到训练端和测试端。均不用、仅测试用、仅训练用、两端都用的 AP 为 29.48、29.93、32.64、33.02。仅在测试端加入时 APₛ 仍为 22.33。[R56](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R56.pdf) 表 3 的 VisDrone 左侧首组从 Base 到 ZoomDet，APₛ 25.5 → 28.1，AP 33.9 → 35.1。放大策略与训练期尺度分布需要一起读。

**对假设的约束**　单帧自适应、整套模型的分辨率和训练测试尺度错配各自改变比较对象。

<a name="q21"></a>

### Q21　预训练是必要条件吗

**条件**　·　DS10　·　[H06](#h06) [H12](#h12)　·　[A9](#a9) [A12](#a12)　·　[回总表](#matrix)

[N13](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N13.pdf) Le-DETR 仍用 ImageNet-1K，主张节省预训练开销。[N67](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N67.pdf) 表 5c 在 C5 → P4 的单尺度设置，加入掩码图像建模预训练为 48.0 → 50.9。[N12](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N12.pdf) 表 5 已采用 DINOv2 骨干后，增加 Objects365 预训练为 53.6 → 54.3，APₛ 为 34.3 → 35.8，APₗ 为 72.4 → 72.3。

[N86](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N86.pdf) 表 1 的 Group DETR v2 组合了大骨干、额外数据和测试时增强。[N45](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N45.pdf) 的不同体量还使用不同来源的骨干与蒸馏。它们说明这些组合可行，无法估计取消任意一项后损失多少。[N13](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N13.pdf) 的轻量配方和 [N67](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N67.pdf) 对单尺度的依赖并不排斥。

[N37](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N37.pdf) 表 6 保持 Dynamic-DINO 配置，训练数据从 O365 加入 GoldG，COCO-val 仍为 45.8，LVIS-minival 的 APall 却从 21.4 升至 33.9。额外数据是否有益还取决于要迁移到哪个词汇集合。

**对假设的约束**　能用较低成本预训练达到好结果，无法界定额外预训练的边际收益。

<a name="q22"></a>

### Q22　Semi-DETR 和 MixPL 的名次

**排序**　·　DS11　·　[H01](#h01) [H06](#h06) [H12](#h12)　·　[A8](#a8) [A9](#a9) [A11](#a11)　·　[回总表](#matrix)

[N73](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N73.pdf) Semi-DETR 在当时的 COCO 标注比例和 VOC 协议中对照已有方法。[N11](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N11.pdf) 表 5 改用每类 k-shot，报告 mAP50–95。能严格比较名次的是 [N11](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N11.pdf) 同表的两列。

|COCO 每类标注数|1|5|10|20|50|100|150|
|---|---:|---:|---:|---:|---:|---:|---:|
|MixPL|8.8|23.3|26.1|30.8|35.8|40.0|41.6|
|Semi-DETR|6.0|20.2|24.6|30.3|37.1|35.4|42.2|
|Semi-DETR 减 MixPL|−2.8|−3.1|−1.5|−0.5|+1.3|−4.6|+0.6|

150-shot 下 VOC 为 55.9 对 63.1，Beetle 为 65.1 对 71.1，均为 Semi-DETR 在前列出。[N33](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N33.pdf) 的 COCO 10% 设置比较 Semi-DETR 43.5 与 STEP-DETR 45.4。比例、每类张数和数据集均不可替换。不能把 [N11](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N11.pdf) 视为同协议复现失败，100-shot 倒退的原因也不能由这一张表确定。

**对假设的约束**　标注采样单位和数据集限定了结论。早期论文没比较后来的对手。

<a name="q23"></a>

### Q23　校准是否损害检测精度

**口径**　·　DS12　·　[H11](#h11) [H03](#h03)　·　[A8](#a8) [A10](#a10) [A11](#a11)　·　[回总表](#matrix)

[S29](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S29.pdf) 的统一正温度缩放保持单个样本得分最高的类别。多类别最大软概率的跨样本排序、类别条件分箱和跨图检测 AP 都没有由此得到不变保证。

[N23](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N23.pdf) 表 4 将 FRCNN 与 FRCNN-G† 比较，DX-20、VBD-CXR、VOC-MIX 的 AP50–95 分别为 10.3 → 10.1、17.6 → 17.1、53.7 → 53.2。作者所说的保持准确率应理解为幅度有限。[R44](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R44.pdf) 表 1 的 CenterNet 条件直方图分箱让 mAP 40.10 → 35.71。换成表 5 的 train 校准，COCO 验证集上 DETR 40.11 → 40.39、RetinaNet 40.82 → 40.79、Faster R-CNN 41.60 → 41.52。不得用 oracle 行替代 train 行。

[N20](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N20.pdf) 表 3 固定指数和线性融合均为 34.8，提出的跨层校准为 35.2。[N21](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N21.pdf) 表 6 的 Cascade R-CNN 横坐标 Cx1-ECE 16.5 → 10.6，但同表 Da-CE 19.3 → 28.1，两者均为越低越好。**即使只看校准指标，结论也取决于量度对象。**

**对假设的约束**　校准误差、同类跨图排序和定位可靠性度量不同，某一项改善不能替代其余两项。

<a name="q24"></a>

### Q24　增加正例究竟帮谁

**条件**　·　新增　·　[H06](#h06) [H02](#h02) [H04](#h04)　·　[A7](#a7) [A9](#a9)　·　[回总表](#matrix)

|论文与对照|原表结果|分配给谁|
|---|---|---|
|[S12](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S12.pdf) 表 9，100 个候选|一对一 43.8，一对五 38.0，一对十 35.6|密集部分，改变分配方式|
|[N84](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N84.pdf) 表 5，Cityscapes|不重复 26.8，重复 2 次 29.5、5 次 28.7|前景标签重复，配合 NMS|
|[S06](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S06.pdf) 表 9|K 为 0、1、2、3、6、8 时为 47.0、46.4、46.7、48.1、48.6、48.6|额外查询组，查询数 T 同时按 300K 变动|
|[S08](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S08.pdf) 表 5|k 从 1 到 5 为 50.1、50.2、50.4、50.5、50.2|有排序衰减的正监督|
|[N06](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N06.pdf) 表 2|46.3 → 48.3|开放词汇 DINO+CLIP，增加一对多语义对齐|

[N01](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N01.pdf) 表 6 仅开质量感知一对多分配为 50.3 → 51.1，已有动态查询再开为 51.4 → 51.9。图 3 的最佳 k 为 4。[N42](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N42.pdf) DEIM 表 6 的 36 轮两行均已开启 Dense O2O，RT-DETRv2（ResNet-50） 的 53.6 → 53.9 和 D-FINE-L 的 54.2 → 54.6 测到的是再加 MAL。不能把这个差值归给增加正样本，更不能把 72 轮基线当同日程对照。

**对假设的约束**　正例注入哪个分支、标签质量和推理去重共同决定最终收益。

<a name="q25"></a>

### Q25　一对多加 NMS 何时领先

**排序**　·　新增　·　[H02](#h02) [H06](#h06)　·　[A9](#a9) [A11](#a11)　·　[回总表](#matrix)

|[S06](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S06.pdf) 表 13，同一评测集|12 轮|24 轮|36 轮|
|---|---:|---:|---:|
|只用一对多训练，推理用 NMS|49.4|50.2|48.8|
|混合训练的一对一分支，无 NMS|48.7|49.9|50.0|
|前者减后者|+0.7|+0.3|−1.2|

即使把后者也加上 NMS，三列为 48.7、50.0、50.0，排序仍然翻转。表中的两种训练用时也不同。这里比较的是输出方案，不能从中分离 NMS 的净效应。

[N73](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N73.pdf) 表 7 一对多阶段为 60k 时 43.5、可免 NMS，延长至 120k 时 44.0、需 NMS。[N33](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N33.pdf) 表 5c 的带 NMS 与免 NMS 组合分别为 45.7 和 45.4，正文同时提到其他模块，不能假定只切换了后处理。[N09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N09.pdf) 表 7 第 5 层一对多加 NMS 为 49.7 / 67.5，第 6 层一对一不加为 49.8 / 67.1，分别为 AP / AP50。两项指标选出的优胜者不同。

**对假设的约束**　训练日程和允许的后处理共同限定哪条输出路线占优。

<a name="q26"></a>

### Q26　偏离匈牙利匹配后，谁受益

**条件**　·　新增　·　[H04](#h04) [H05](#h05) [H03](#h03)　·　[A7](#a7) [A8](#a8)　·　[回总表](#matrix)

[N03](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N03.pdf) 表 3 从 Hungarian 换 SA-Matching，mAP 42.7 → 49.0，APₛ 25.0 → 29.6。[N07](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N07.pdf) 表 1 从 Hungarian 换为可学习的稀疏对应，AP 25.4 → 26.1，APₛ 11.2 → 10.7，APₗ 37.1 → 41.3。[N03](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N03.pdf) 改变匹配规则，[N07](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N07.pdf) 改变对应表示和学习方式，后者的回退集中在小目标。两者并未在同个模型上比较同一替代算法。

[N40](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N40.pdf) 表 4 在 Align-DETR 上加入 RTP，12 轮 AP 为 50.2 → 50.6，24 轮 51.3 → 51.9。[N59](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N59.pdf) 图 1 与表 2 则显示 EMA 的较稳定对应可以作为额外指导。**没有硬分配仍能学习，不能据此推论不稳定更好。** [N07](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N07.pdf) §4.1 写 50 轮，表 1 及 §4.3 明确用 20 轮，本文按具体对照记录。表 2 的 53 ms 与 25 ms 只涉及匹配相关计算，不是整轮训练时间。

**对假设的约束**　匹配器的最优解、监督的连续性、不同尺度的学习质量必须分别判断。

<a name="q27"></a>

### Q27　最后一层能否直接教前层

**条件**　·　新增　·　[H10](#h10) [H06](#h06)　·　[A9](#a9) [A12](#a12)　·　[回总表](#matrix)

[S09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S09.pdf) 表 5 以 FDR 的 53.8 为起点，普通定位蒸馏为 53.7，GO-LSD 为 54.5。正文把前者描述为进一步增加，表内数值实际下降 0.1。结合 Q12，层平均领先只支持把末层当成候选教师。

- [N29](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N29.pdf) 表 VI 的 DETRDistill 基线为 41.9，直接换成 GT 的变体 42.2，替换全部 logits 为 42.3，所提修正为 42.6。表 VII 只从第 6 阶段开始修正为 41.9，从第 2 阶段开始为 42.6。这是修正教师输出从何处开始，并不代表第 2 层预测恒优于末层。
- [N30](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N30.pdf) 表 3 在编码器已蒸馏的 55.78 上加逐层目标替换，到 56.12，后续提案监督和冲突掩码合计到 56.23。表 4 另分离了来源对齐和质量门控。
- [N63](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N63.pdf) 表 1 中不对齐的蒸馏点使 36.2 → 35.1，按前景相似性为 37.2，通用相似点为 37.4。[N64](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N64.pdf) 表 6 的局部预测蒸馏基线是 26.4，仅正例 26.7，易负例 26.1，困难负例一项为 29.4。

后两项限定了“向谁传递”，不能直接回答哪个教师层最好。

**对假设的约束**　指导信号来自哪一层、是否对齐相同目标以及是否筛掉较差教师预测都会影响迁移。

<a name="q28"></a>

### Q28　跨域增益能否覆盖每种天气

**条件**　·　新增　·　[H12](#h12) [H08](#h08)　·　[A6](#a6) [A9](#a9) [A12](#a12)　·　[回总表](#matrix)

[N50](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N50.pdf) SA-DETR 表 I 在已有增强、适配器和测试时增强的模型上加 OCL，白天雾景 mAP50 为 42.1 → 41.7，黄昏雨景 45.3 → 46.5，夜雨 22.9 → 24.5，源域 64.3 持平。与最初的 DINO 38.0 相比，雾景最终仍有改善。一个模块的局部负贡献和整套方法的总体正贡献同时成立。

[N48](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N48.pdf) 表 4 从单用 WaveNP 到再加 DAQS，夜雨 25.0 → 25.6，黄昏雨景 42.4 → 42.1。[N49](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N49.pdf) 表 6 是另一种情形，Cityscapes → Foggy Cityscapes 目标域适配中，RT-DETR（ResNet-34） 由 35.6 增至完整方法 50.4。使用目标域数据和完全未见该域的泛化结果不能互为重复。[N27](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N27.pdf) 总结了域迁移问题，仅用作综述。

[N28](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N28.pdf) 表 4 在增量跨域任务中通过 LoRA 保持旧类知识，FSS 从 7.52 提至 98.11，同时当前新类 mAP 由 51.49 降至 0.07。这里的“稳定”衡量防遗忘能力，与 H05 的匹配稳定性不同。

**对假设的约束**　整体泛化改善不足以证明每个域都受益。跨域结果只间接约束查询选择。

<a name="q29"></a>

### Q29　几何信息越多越好吗

**条件**　·　新增　·　[H03](#h03) [H08](#h08)　·　[A6](#a6) [A8](#a8)　·　[回总表](#matrix)

[S12](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S12.pdf) 表 4 固定内容查询来自密集候选，从二维参考点加到四维参考框是 42.0 → 43.0。[N24](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N24.pdf) RiO-DETR 表 9 的旋转检测也从只编码中心的 72.56 提高到带宽高的 73.81 AP50。然而只在中心上再加角度为 72.34，在中心和尺寸上加角度为 73.57，分别低 0.22 和 0.24。此处比较的是查询编码，未删除旋转框回归目标。

[N25](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N25.pdf) 附表 S4 在 DOTA-v2.0、30% 标注下，从固定可靠性代价换为交换不变代价，AP50 为 42.45 → 42.33，AP75 为 23.60 → 23.95，mAP 为 24.14 → 24.11。[N47](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N47.pdf) 表 3 加入 GW 距离时，AP 49.2 → 49.3，AP75 53.9 → 53.6，APₛ 31.7 → 32.4。几何表达的改进不能从单一定位阈值外推到所有阈值。

[N15](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N15.pdf) 表 II 的不同频域核对照为基线 28.7、Haar 30.0、Fourier 30.3、论文所列 Garbor 31.3。它涉及图像表征，并未改变框的几何定义，故不参与上述方向判断。

**对假设的约束**　几何参数参与表示、回归和评价的方式不同，增加维度不保证信息可用。

<a name="q30"></a>

### Q30　提高分类权重后方向是否固定

**文内**　·　新增　·　[H04](#h04) [H12](#h12)　·　[A7](#a7) [A12](#a12)　·　[回总表](#matrix)

[N78](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N78.pdf) 表 7 固定 ResNet-50 和冻结阶段，逐对比较类别权重 1 → 2。两套学习率分别为骨干、采样偏移及参考点、编解码器的学习率。

|训练模型|2×10⁻⁵、2×10⁻⁵、2×10⁻⁴|1×10⁻⁵、1×10⁻⁴、1×10⁻⁴|
|---|---|---|
|双阶段 Deformable DETR，50 轮|48.0 → 47.0|48.2 → 46.9|
|H-DETR，12 轮|48.9 → 49.1|48.5 → 48.4|
|DINO，12 轮|49.4 → 49.7|49.0 → 49.0|

H-DETR 跨两套学习率时符号变化。此行只是 Q02、Q07、Q08 的归因警示，不能认定那些论文的反转已经由学习率解释。[N05](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N05.pdf) 表 7a 另显示 LVIS minival 上辅助教师权重 0、0.05、0.1、0.2 的 Fixed AP 分别为 32.2、31.6、35.2、34.3。这里调的是另一种权重。

**对假设的约束**　监督配方本身足以改变边际收益，限制把差值归因给架构的做法。

<a name="q31"></a>

### Q31　更干净的伪标签是否一定更好

**条件**　·　新增　·　[H01](#h01) [H04](#h04) [H06](#h06)　·　[A8](#a8) [A7](#a7) [A9](#a9)　·　[回总表](#matrix)

[N73](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N73.pdf) 表 5 的跨视图一致性训练中，固定 0.4 筛选的伪标签精度 81.5%、召回 41.3%，最终 mAP 42.8。按代价做 GMM 筛选，精度降至 77.6%，召回升至 52.1%，最终 mAP 43.5。只追求最高召回也不够，均值加标准差策略召回 54.0%，最终 43.1。表 8 的阈值从 0.2 增至 0.6，最佳值在中间的 0.4。

[N39](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N39.pdf) 表 4 固定域对齐损失 Ldis，把 Mean Teacher 标签换成 DINO 标注器，Cityscapes → BDD100K 的最佳 mAP 从 31.8 升至 46.8。它没有固定伪标签覆盖率。[N26](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N26.pdf) 图 5、图 7 讨论增量检测中质量不佳的强制匹配把背景当成前景，[N28](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N28.pdf) 表 4 考察新旧类别和未知目标的分离。**错误补正例和漏掉真目标是两种相反风险。** 没有一项直接测出了全监督 COCO 中未匹配预测可安全当负例的比例。

[N33](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N33.pdf) 表 5e 的伪标签引导查询精炼，简单拼接 45.1，查询相似性选择 45.4。[N10](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N10.pdf) 表 3 在 Endoscapes 的 12.5% 标注设置下，以点到框任务比较 FFN 24.0、5 专家 24.5、8 专家 24.2、CLICK-MoE 27.8。与 COCO 相比，弱标签类型和模型一起变化，不能将其与 [N73](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N73.pdf) 的比例组直接相减。

**对假设的约束**　伪标签精度、覆盖率和未匹配项中的真目标比例不可互换。

<a name="q32"></a>

### Q32　高置信度能否指示追加计算的价值

**归因**　·　新增　·　[H09](#h09) [H08](#h08) [H11](#h11)　·　[A2](#a2) [A6](#a6) [A10](#a10)　·　[回总表](#matrix)

[R34](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R34.pdf) 表 5 提供了两个容易混用的参照。VisDrone2019-DET 全图 18.446，预测密度 Top-2 为 21.690，学习效用 Top-2 为 21.725。相对整图约 +3.28，相对密度规则按原表仅 **+0.035**。同表的离线 NDCG@2 从 83.04% 升至 88.79%，且只在理想 Top-2 收益为正的 532/548 张图上统计。离线排序差和全量 AP 差不能等同。

[N55](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N55.pdf) 表 4 同一 38.3 基线下，单路由自注意力、交叉注意力、前馈层为 40.6、32.5、23.1，组合策略为 43.1。[R36](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R36.pdf) 表 12 显示即使调用次数相同，区域选择和合并策略也会影响结果。[R41](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R41.pdf) 图 2 的分类级联、[R54](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R54.pdf) 表 16 的视觉问答提供跨任务边界，不作为 DETR 的独立重复。

[S19](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S19.pdf) 表 3 在 RT-DETRv2-S 上把采样点由 86,400 减为 43,200、21,600，AP 由 47.9 到 47.7、47.3。它调整的是每次解码采样的成本，不能与删除同样比例的查询或编码器 token 等同。

**对假设的约束**　目标存在的把握、当前结果是否正确、再观察能否改善结果是三个问题。

<a name="q33"></a>

### Q33　更多查询能否持续提高 AP

**条件**　·　新增　·　[H07](#h07) [H08](#h08)　·　[A6](#a6) [A10](#a10) [A11](#a11)　·　[回总表](#matrix)

[R52](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R52.pdf) DG-DETR 表 8 的 AI-TOD 固定 300、500、900 查询 AP 为 25.3、27.1、25.9，计算量 90.4、130.1、159.2 GFLOPs。动态 DGDQM 为 28.2 / 92.7 GFLOPs。这里是 AI-TOD，不能与 AI-TOD-v2 的绝对数值拼接。

[R53](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R53.pdf) 表 1 的 AI-TOD-v2 在 300、600、900、1500 时为 34.6、35.0、35.1、35.1。[N41](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N41.pdf) 表 4 在 CrowdHuman 上，500、1000、2000 查询的 AP 为 93.58、93.75、93.77，而越低越好的 MR⁻² 为 39.20、39.20、39.21。**预算上升的后段可下降、持平或微升**，查询范围与实现不同。此处只比较各自曲线的方向。

[N04](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N04.pdf) 表 5 是在 300 个解码器查询之外额外加入编码器候选，0 → 700 个额外候选时 Fixed AP 33.1 → 35.3。[N38](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N38.pdf) 表 11 在 V3Det 选择 50、100、200 个类别查询，AP 为 51.8、52.3、52.2，类别召回指标为 78.4、83.3、87.5。它们都不等于增加实例解码器容量。

**对假设的约束**　预算、候选数和实际覆盖的不同实例数不能互代。

<a name="q34"></a>

### Q34　同一模块有没有稳定的独立贡献

**文内**　·　新增　·　[H12](#h12) [H06](#h06)　·　[A12](#a12) [A9](#a9)　·　[回总表](#matrix)

把每篇论文内部的两个条件并排，可以看到为什么跨论文容易出现相反的模块结论。差值都用加入同一项后减去加入前的报告值。

|原表与加入项|条件一|条件二|两项增益之差，条件二减条件一|
|---|---|---|---:|
|[N19](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N19.pdf) UAV-DETR 表 4，加入 C 即 WTConv 频率感知骨干|无全局注意力 D，60.61 → 59.19，−1.42|有 D，61.40 → 62.56，+1.16|+2.58|
|[R31](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R31.pdf) QueryDet 表 3，加入 HR 高分辨率层|无 RB，37.46 → 36.10，−1.36|有 RB，37.66 → 38.11，+0.45|+1.81|
|[N32](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N32.pdf) CLoCKDistill 表 5，增加 FPN 蒸馏|无记忆蒸馏，56.1 → 57.4，+1.3|有记忆蒸馏，59.9 → 58.1，−1.8|−3.1|

[N19](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N19.pdf) 的共同起点是 O+A+B，C 行同时影响模型大小。[R31](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R31.pdf) 的 RB 为跨层损失再平衡。[N32](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N32.pdf) 的任务为 KITTI 上的 DINO 蒸馏。三项差值均由表内四格复算，不相加、不排序，也没有方差可据以检验交互显著性。与之对照，Q15 的 [N18](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N18.pdf) 在两种预算下换排序均为 +0.4。

**对假设的约束**　单一基线的消融不足以给出固定贡献。这里列的是三个文内对照，不把三个不同模块合成一个效应。

<a name="q35"></a>

### Q35　VFL 换到另一套 DETR 配方后为何变号

**反转**　·　新增　·　[H04](#h04) [H11](#h11) [H12](#h12)　·　[A7](#a7) [A10](#a10) [A12](#a12)　·　[回总表](#matrix)

[S08](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S08.pdf) 表 3 在 DINO 上，Focal Loss → VFL 的 AP 为 49.0 → 48.7，AP50 为 66.0 → 67.0，AP75 为 53.5 → 52.3。[N53](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N53.pdf) Relation DETR 表 5 用 ResNet-50、1×，方法部分说明混合训练沿用 DINO 与 H-DETR 的配置。下表固定不加对比项，只按其余开关配对。

|[N53](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N53.pdf) 表 5|未勾选 VFL|勾选 VFL|差值|
|---|---:|---:|---:|
|无位置关系模块|49.9|50.9|+1.0|
|有位置关系模块|50.3|51.2|+0.9|

[N53](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N53.pdf) 原表给 50.9 标的 +0.6 是相对上一行 50.3，两行同时改变 VFL 与关系模块，无法代表 VFL 单项。[N53](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N53.pdf) 称带 VFL 的模型为优化基线，两篇配置并不相同。Q07 的 QFL 和此处 VFL 是两种损失，不能把两组读成同一次实验。

**对假设的约束**　必须先对齐关系模块的开关。对照支持损失收益依赖整套训练配置，未确认其中哪一项导致变号。

<a name="excluded"></a>

## 六组排除项和两篇待核原表

沿用 DeepSeek 排除项的顺序。排除只针对列出的成对主张，原论文的其他证据仍可进入主表。

|编号|原始候选|关联假设|保留或排除的理由|
|---|---|---|---|
|X1|[N45](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N45.pdf) DEIMv2 与 [S09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S09.pdf) D-FINE|H06、H10 · A9|[N45](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N45.pdf) 表 2 只对 Pico、Femto、Atto 关掉局部损失。容量和损失组合都不同，保留为边界。|
|X2|[N74](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N74.pdf) 文中转述的 Mask2Former|H12 · A4、A5|库外二手结论且任务不同。Q11 使用 [N74](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N74.pdf) 自己的表 10。|
|X3|[R20](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R20.pdf)、[S20](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S20.pdf)、[N60](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N60.pdf)、[N13](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N13.pdf) 等实时榜单|H12 · A11、A12|硬件、精度、NMS 计时与部署实现未对齐。YOLOv12 的二手结果不单列为库内论文。|
|X4|[N32](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N32.pdf) 关于编码器记忆的“通常看法”|H06 · A9|没有可定位的对方实验。表 5 的实测交互另见 Q10、Q34。|
|X5|[R44](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R44.pdf) 对最初推导的修正|H11 · A10、A11|同文的预期与实测不同。跨方法数值另见 Q23。|
|X6|[N25](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N25.pdf) 对 [N73](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N73.pdf) 损失写法的指正|H03、H04 · A7、A8|公式歧义本身没有成对实验。[N25](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N25.pdf) 的附表 S4 另见 Q29。|

**另有两条不能升级为定量矛盾。** [N08](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N08.pdf) 的摘要及正文索引表明，它在保留一对一匹配时通过查询图和反向传播共享信息。它限制“协作必然需要增加正例”的说法，关联 H02、H06、A7、A9。[N22](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N22.pdf) 以定位不确定性区分检测可靠性，关联 H03、H11、A8、A10。索引提示其附录 D 与表 1、5 对 TT100K 上 GRACE 和 EMM 的相对名次可能有出入。未独立读到这两篇完整原表，未纳入 35 项的定量依据，也没有把该提示算作论文勘误。

**速度与精度的另一处口径差。** [N31](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N31.pdf) 表 5 的 QR-LW-DETR Tiny 浮点 AP 42.0，同表只量化编码器线性层为 41.8，只将 GELU 换成 ShiftGELU 为 0.0。这是逐算子敏感性分析。[N80](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N80.pdf) 表 3 在 DETR-[R50](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R50.pdf) 的 4-4-8 设置下，量化基线 34.1、Q-DETR 39.4、浮点 42.0。相对量化基线恢复了精度，相对浮点仍有损失。两个表的量化对象和训练条件不同。[N62](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N62.pdf) 的输入扰动鲁棒性和 [N77](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N77.pdf) 的综述也不作为独立的常规部署对照。

<a name="inventory"></a>

## 176 篇逐篇核对索引

编号打开固定版 PDF。**库** 表示仓库原件与清单哈希相符，**文** 表示读到同题公开正文的相关段落，**摘** 表示只使用摘要及正文索引。公开版本的链接优先给出论文作者或出版方入口，部分公开 PDF 经索引镜像读取。文末编号旁的年份为清单 year 原值，★ 沿用上文的两年并集口径。

“见”表示逐项证据引到该文，包含数值对照、机制说明和背景引用。其余行给出最接近的问题和未单列为矛盾的原因。相同表格被多次引用只算一篇。

### N 组 · 补充文献 90 篇

|编号|年份|核对|论文|对读或边界|
|---|---|---|---|---|
|[N01](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N01.pdf)|2026 ★|[文](https://arxiv.org/html/2603.06917v1)|PaQ-DETR: Learning Pattern and Quality-Aware Dynamic Queries for Object Detection|见 [Q08](#q08) [Q24](#q24)|
|[N02](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N02.pdf)|2025 ★|库|Dual-R-DETR: Resolving Query Competition with Pairwise Routing in Transformer Decoders|见 [Q17](#q17)|
|[N03](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N03.pdf)|2026 ★|库|SA-Matching DETR: A Lightweight Transformer Detector with Enhanced Scale Adaptive Matching|见 [Q26](#q26)|
|[N04](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N04.pdf)|2026 ★|库|OV-DEIM: Real-time DETR-Style Open-Vocabulary Object Detection with GridSynthetic Augmentation|见 [Q33](#q33)|
|[N05](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N05.pdf)|2026 ★|库|RT-DETR-World: Transferring Rich LLM Semantics to Real-Time Open-Vocabulary Detection|见 [Q30](#q30)|
|[N06](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N06.pdf)|2026 ★|库|HDINO: A Concise and Efficient Open-Vocabulary Detector|见 [Q24](#q24)|
|[N07](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N07.pdf)|2026 ★|库|Beyond Hungarian: Match-Free Supervision for End-to-End Object Detection|见 [Q26](#q26)|
|[N08](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N08.pdf)|2026 ★|[摘](https://arxiv.org/abs/2609.26092)|Match One, Learn with Graph: One-to-Graph Query Collaboration with Backward Sharing for Object Detection|[Q09](#q09) · 论文摘要和表 5–6 索引涉及查询图、梯度共享与重复误检。保留一对一标签，不能按一对多正例计数。|
|[N09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N09.pdf)|2026 ★|[文](https://arxiv.org/pdf/2605.23507)|MDS-DETR: DETR with Masked Duplicate Suppressor|见 [Q01](#q01) [Q04](#q04) [Q06](#q06) [Q13](#q13) [Q25](#q25)|
|[N10](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N10.pdf)|2026 ★|[文](https://arxiv.org/pdf/2601.13954)|DExTeR: Weakly Semi-Supervised Object Detection with Class and Instance Experts for Medical Imaging|见 [Q31](#q31)|
|[N11](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N11.pdf)|2026 ★|库|Practical Insights into Semi-Supervised Object Detection Approaches|见 [Q22](#q22)|
|[N12](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N12.pdf)|2025 ★|[文](https://arxiv.org/html/2511.09554v1)|RF-DETR: Neural Architecture Search for Real-Time Detection Transformers|见 [Q03](#q03) [Q20](#q20) [Q21](#q21)|
|[N13](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N13.pdf)|2026 ★|库|Le-DETR: Revisiting Real-Time Detection Transformer with Efficient Encoder Design|见 [Q03](#q03) [Q21](#q21)|
|[N14](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N14.pdf)|2026 ★|库|H2-DETR: Hierarchical Hybrid Vision Transformer for Real-Time Object Detection|见 [Q10](#q10)|
|[N15](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N15.pdf)|2026 ★|库|D³R-DETR: DETR with Dual-Domain Density Refinement for Tiny Object Detection in Aerial Images|见 [Q29](#q29)|
|[N16](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N16.pdf)|2026 ★|[文](https://arxiv.org/abs/2611.07994)|Reviving the Discarded High-Resolution Feature for Transformer-Based Tiny Object Detection|见 [Q11](#q11) [Q16](#q16)|
|[N17](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N17.pdf)|2026 ★|库|ORDR-DETR: Objectness-Guided Query Ranking and Detail Refinement for Fine-Grained Object Detection|见 [Q16](#q16)|
|[N18](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N18.pdf)|2026 ★|库|DAMoE-DETR: Adaptive Mixture-of-Experts Feature Transformation for Density-Heterogeneous Tiny Object Detection|见 [Q15](#q15) [Q16](#q16) [Q34](#q34)|
|[N19](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N19.pdf)|2026 ★|[文](https://arxiv.org/html/2603.22841v1)|UAV-DETR: DETR for Anti-Drone Target Detection|见 [Q34](#q34)|
|[N20](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N20.pdf)|2026 ★|库|CLSC DETR: Reliable Candidate Ranking via Cross Layer Geometric Support for UAV Small Object Detection|见 [Q23](#q23)|
|[N21](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N21.pdf)|2026 ★|库|Rethinking Detection Calibration: A Coordinate and Direction Perspective|见 [Q23](#q23)|
|[N22](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N22.pdf)|2026 ★|[摘](https://arxiv.org/abs/2610.01409)|Localisation-Aware Uncertainty for Pretrained Object Detection|[Q23](#q23) · 摘要和表 1、5 索引区分定位不确定性与检测框输出。TT100K 上 GRACE 与 EMM 的名次需对原表，暂不裁决。|
|[N23](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N23.pdf)|2026 ★|[文](https://arxiv.org/pdf/2605.24722)|Calibrating Probabilistic Object Detectors with Annotator Disagreement|见 [Q23](#q23)|
|[N24](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N24.pdf)|2026 ★|[文](https://arxiv.org/html/2603.09411v1)|RiO-DETR: DETR for Real-time Oriented Object Detection|见 [Q29](#q29)|
|[N25](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N25.pdf)|2026 ★|库|Oriented Semi-DETR for Semi-Supervised Aerial Object Detection|见 [Q29](#q29)|
|[N26](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N26.pdf)|2026 ★|库|Better Matching, Less Forgetting: A Quality-Guided Matcher for Transformer-based Incremental Object Detection|见 [Q31](#q31)|
|[N27](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N27.pdf)|2026 ★|[文](https://arxiv.org/pdf/2604.08230)|Generalization Under Scrutiny: Cross-Domain Detection Progresses, Pitfalls, and Persistent Challenges|见 [Q28](#q28)|
|[N28](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N28.pdf)|2026 ★|[文](https://openaccess.thecvf.com/content/CVPR2026/papers/Monga_EW-DETR_Evolving_World_Object_Detection_via_Incremental_Low-Rank_DEtection_TRansformer_CVPR_2026_paper.pdf)|EW-DETR: Evolving World Object Detection via Incremental Low-Rank DEtection TRansformer|见 [Q28](#q28) [Q31](#q31)|
|[N29](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N29.pdf)|2026 ★|库|Enhanced Knowledge Distillation for Detection Transformer via Teacher Prediction Refinement|见 [Q27](#q27)|
|[N30](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N30.pdf)|2026 ★|库|TAED: Trajectory-Aligned Encoder--Decoder Distillation for Detection Transformers|见 [Q10](#q10) [Q27](#q27)|
|[N31](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N31.pdf)|2026 ★|[文](https://arxiv.org/abs/2607.24981)|Enabling Fully Integer-Only Inference for Lightweight Detection Transformers|[Q30](#q30) · 表 5 的量化位置敏感性属于部署精度控制，详见排除项之后的说明。|
|[N32](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N32.pdf)|2026 ★|[文](https://openaccess.thecvf.com/content/WACV2026/papers/Lan_CLoCKDistill_Consistent_Location_and_Context_aware_Knowledge_Distillation_for_DETRs_WACV_2026_paper.pdf)|CLoCKDistill: Consistent Location-and-Context-aware Knowledge Distillation for DETRs|见 [Q10](#q10) [Q34](#q34)|
|[N33](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N33.pdf)|2025 ★|[文](https://openaccess.thecvf.com/content/ICCV2025/papers/Shehzadi_STEP-DETR_Advancing_DETR-based_Semi-Supervised_Object_Detection_with_Super_Teacher_and_ICCV_2025_paper.pdf)|STEP-DETR: Advancing DETR-based Semi-Supervised Object Detection with Super Teacher and Pseudo-Label Guided Text Queries|见 [Q22](#q22) [Q25](#q25) [Q31](#q31)|
|[N34](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N34.pdf)|2025 ★|[文](https://arxiv.org/pdf/2502.05147)|LP-DETR: Layer-wise Progressive Relations for Object Detection|见 [Q17](#q17)|
|[N35](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N35.pdf)|2025 ★|[文](https://arxiv.org/pdf/2507.19807)|DS-Det: Single-Query Paradigm and Attention Disentangled Learning for Flexible Object Detection|见 [Q17](#q17)|
|[N36](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N36.pdf)|2025 ★|库|Mr. DETR: Instructive Multi-Route Training for Detection Transformers|见 [Q09](#q09)|
|[N37](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N37.pdf)|2025 ★|[文](https://arxiv.org/html/2507.17436v1)|Dynamic-DINO: Fine-Grained Mixture of Experts Tuning for Real-time Open-Vocabulary Object Detection|见 [Q21](#q21)|
|[N38](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N38.pdf)|2025 ★|库|CQ-DINO: Mitigating Gradient Dilution via Category Queries for Vast Vocabulary Object Detection|见 [Q33](#q33)|
|[N39](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N39.pdf)|2025 ★|库|Large Self-Supervised Models Bridge the Gap in Domain Adaptive Object Detection|见 [Q31](#q31)|
|[N40](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N40.pdf)|2024 ★|[文](https://arxiv.org/pdf/2503.04107)|Fractional Correspondence Framework in Detection Transformer|见 [Q26](#q26)|
|[N41](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N41.pdf)|2024 ★|库|Dense Object Detection Based on De-homogenized Queries|见 [Q33](#q33)|
|[N42](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N42.pdf)|2024 ★|库|DEIM: DETR with Improved Matching for Fast Convergence|见 [Q24](#q24)|
|[N43](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N43.pdf)|2025 ★|库|RT-DETRv3: Real-time End-to-End Object Detection with Hierarchical Dense Positive Supervision|见 [Q09](#q09) [Q19](#q19)|
|[N44](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N44.pdf)|2026 ★|[文](https://arxiv.org/pdf/2510.25257)|RT-DETRv4: Painlessly Furthering Real-Time Object Detection with Vision Foundation Models|见 [Q10](#q10)|
|[N45](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N45.pdf)|2025 ★|库|Real-Time Object Detection Meets DINOv3|见 [Q21](#q21)|
|[N46](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N46.pdf)|2025 ★|[文](https://arxiv.org/pdf/2509.08738)|CrowdQuery: Density-Guided Query Module for Enhanced 2D and 3D Detection in Crowded Scenes|见 [Q15](#q15)|
|[N47](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N47.pdf)|2025 ★|[文](https://arxiv.org/pdf/2507.14855)|An Uncertainty-aware DETR Enhancement Framework for Object Detection|见 [Q29](#q29)|
|[N48](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N48.pdf)|2025 ★|库|DG-DETR: Toward Domain Generalized Detection Transformer|见 [Q28](#q28)|
|[N49](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N49.pdf)|2025 ★|库|RT-DATR: Real-time Unsupervised Domain Adaptive Detection Transformer with Adversarial Feature Alignment|见 [Q28](#q28)|
|[N50](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N50.pdf)|2026 ★|[文](https://arxiv.org/pdf/2504.20498)|Style-Adaptive Detection Transformer for Single-Source Domain Generalized Object Detection|见 [Q28](#q28)|
|[N51](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N51.pdf)|2025 ★|库|Detection Transformers Under the Knife: A Neuroscience-Inspired Approach to Ablations|见 [Q17](#q17)|
|[N52](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N52.pdf)|2024|[文](https://arxiv.org/pdf/2403.16131)|Salience DETR: Enhancing Detection Transformer with Hierarchical Salience Filtering Refinement|见 [Q18](#q18)|
|[N53](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N53.pdf)|2024|库|Relation DETR: Exploring Explicit Position Relation Prior for Object Detection|见 [Q35](#q35)|
|[N54](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N54.pdf)|2024|库|Enhancing DETRs Variants through Improved Content Query and Similar Query Aggregation|见 [Q01](#q01)|
|[N55](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N55.pdf)|2024|库|QR-DETR : Query Routing for Detection Transformer|见 [Q32](#q32)|
|[N56](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N56.pdf)|2024|[文](https://openaccess.thecvf.com/content/CVPR2024/papers/Zhao_MS-DETR_Efficient_DETR_Training_with_Mixed_Supervision_CVPR_2024_paper.pdf)|MS-DETR: Efficient DETR Training with Mixed Supervision|见 [Q09](#q09)|
|[N57](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N57.pdf)|2024|库|Grounding DINO: Marrying DINO with Grounded Pre-Training for Open-Set Object Detection|[Q31](#q31) · 文本定义检测目标，未提及物体的语义不同于闭集漏标。|
|[N58](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N58.pdf)|2024|库|Real-time Transformer-based Open-Vocabulary Detection with Efficient Fusion Head|[Q03](#q03) · 表 3 比较开放词汇检测的组件耗时，未隔离相同解码深度。|
|[N59](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N59.pdf)|2024|库|OD-DETR: Online Distillation for Stabilizing Training of Detection Transformer|见 [Q07](#q07) [Q19](#q19) [Q26](#q26)|
|[N60](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N60.pdf)|2024|库|LW-DETR: A Transformer Replacement to YOLO for Real-Time Detection|[Q03](#q03) · 表 2 含训练与推理多项变化，另作为 N12 的参照。|
|[N61](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N61.pdf)|2024|库|Language-conditioned Detection Transformer|[Q31](#q31) · 语言条件下的目标集随输入变化，不能按固定类别的漏标处理。|
|[N62](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N62.pdf)|2026 ★|[文](https://arxiv.org/html/2412.18718v1)|Evaluating the Adversarial Robustness of Detection Transformers|[Q17](#q17) · 施加对抗性输入和移除自注意力是不同干预，不能互算 AP 差。|
|[N63](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N63.pdf)|2024|库|KD-DETR: Knowledge Distillation for Detection Transformer with Consistent Distillation Points Sampling|见 [Q10](#q10) [Q27](#q27)|
|[N64](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N64.pdf)|2024|[文](https://arxiv.org/pdf/2409.06443)|Knowledge Distillation via Query Selection for Detection Transformer|见 [Q10](#q10) [Q27](#q27)|
|[N65](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N65.pdf)|2023|[文](https://arxiv.org/pdf/2307.12612)|Less is More: Focus Attention for Efficient DETR|见 [Q18](#q18)|
|[N66](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N66.pdf)|2023|库|Enhanced Training of Query-Based Object Detection via Selective Query Recollection|见 [Q12](#q12)|
|[N67](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N67.pdf)|2023|[文](https://arxiv.org/pdf/2308.01904)|DETR Does Not Need Multi-Scale or Locality Design|见 [Q01](#q01) [Q11](#q11) [Q21](#q21)|
|[N68](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N68.pdf)|2023|库|Detection Transformer with Stable Matching|见 [Q02](#q02) [Q04](#q04) [Q08](#q08) [Q19](#q19)|
|[N69](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N69.pdf)|2023|[文](https://arxiv.org/pdf/2303.12776)|Dense Distinct Query for End-to-End Object Detection|见 [Q01](#q01) [Q15](#q15) [Q19](#q19)|
|[N70](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N70.pdf)|2023|[文](https://arxiv.org/pdf/2310.08854)|Rank-DETR for High Quality Object Detection|[Q02](#q02) · 关注质量排序与匹配代价，IoU 指数与类别分数指数不同。|
|[N71](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N71.pdf)|2023|库|Decoupled DETR: Spatially Disentangling Localization and Classification for Improved End-to-End Object Detection|见 [Q02](#q02)|
|[N72](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N72.pdf)|2023|库|Enhancing Your Trained DETRs with Box Refinement|见 [Q03](#q03)|
|[N73](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N73.pdf)|2023|[文](https://arxiv.org/html/2307.08095v1)|Semi-DETR: Semi-Supervised Object Detection with Detection Transformers|见 [Q22](#q22) [Q25](#q25) [Q31](#q31)|
|[N74](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N74.pdf)|2023|库|Mask DINO: Towards A Unified Transformer-based Framework for Object Detection and Segmentation|见 [Q11](#q11)|
|[N75](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N75.pdf)|2023|库|D2Q-DETR: Decoupling and Dynamic Queries for Oriented Object Detection with Transformers|见 [Q15](#q15)|
|[N76](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N76.pdf)|2023|库|DETR with Additional Global Aggregation for Cross-domain Weakly Supervised Object Detection|[Q28](#q28) · 图像级弱监督叠加跨域迁移，目标域标注制度不同。|
|[N77](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N77.pdf)|2025 ★|[文](https://pmc.ncbi.nlm.nih.gov/articles/PMC12526829/)|Object Detection with Transformers: A Review|[Q19](#q19) · DETR 综述。追溯其引文，避免把综述计作独立重复。|
|[N78](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N78.pdf)|2023|库|detrex: Benchmarking Detection Transformers|见 [Q04](#q04) [Q08](#q08) [Q30](#q30)|
|[N79](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N79.pdf)|2023|[文](https://arxiv.org/pdf/2211.10156)|DETRDistill: A Universal Knowledge Distillation Framework for DETR-families|见 [Q10](#q10)|
|[N80](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N80.pdf)|2023|库|Q-DETR: An Efficient Low-Bit Quantized Detection Transformer|[Q30](#q30) · 表 3 低比特训练相对量化基线的恢复量不同于相对浮点基线的净损失。|
|[N81](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N81.pdf)|2022|[文](https://arxiv.org/html/2207.08914v1)|Conditional DETR V2: Efficient Detection Transformer with Box Queries|[Q29](#q29) · 表 3 的宽高编码与水平方向的框查询有关，未测旋转角。|
|[N82](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N82.pdf)|2022|库|Open-Vocabulary DETR with Conditional Matching|[Q26](#q26) · 开放词汇条件匹配改变目标定义，不能和闭集软分配直接排序。|
|[N83](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N83.pdf)|2022|[文](https://arxiv.org/pdf/2203.06883)|Accelerating DETR Convergence via Semantic-Aligned Matching|[Q19](#q19) · 表 3 搜索范围与语义对齐有交互，未排除其他收敛因素。|
|[N84](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N84.pdf)|2022|[文](https://arxiv.org/pdf/2203.09507)|Towards Data-Efficient Detection Transformers|见 [Q05](#q05) [Q06](#q06) [Q11](#q11) [Q24](#q24)|
|[N85](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N85.pdf)|2022|[文](https://openaccess.thecvf.com/content/CVPR2022/papers/Bar_DETReg_Unsupervised_Pretraining_With_Region_Priors_for_Object_Detection_CVPR_2022_paper.pdf)|DETReg: Unsupervised Pretraining with Region Priors for Object Detection|[Q21](#q21) · 表 3 少样本迁移用区域先验，区别于全量 COCO 预训练消融。|
|[N86](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N86.pdf)|2022|库|Group DETR v2: Strong Object Detector with Encoder-Decoder Pretraining|见 [Q21](#q21)|
|[N87](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N87.pdf)|2022|[文](https://openreview.net/pdf?id=e42KbIw6Wb)|Pix2seq: A Language Modeling Framework for Object Detection|[Q26](#q26) · 序列生成也能输出目标集合。改变了输出表示，不能孤立评价匹配器。|
|[N88](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N88.pdf)|2024|[文](https://arxiv.org/pdf/2211.09768)|D³ETR: Decoder Distillation for Detection Transformer|见 [Q03](#q03)|
|[N89](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N89.pdf)|2022|[文](https://arxiv.org/pdf/2011.09094)|UP-DETR: Unsupervised Pre-training for Object Detection with Transformers|[Q21](#q21) · 表 2–3 无监督预训练与单样本迁移分开报告，对照不同于 N13 的骨干预训练。|
|[N90](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N90.pdf)|2021|[文](https://arxiv.org/pdf/2011.10881)|Rethinking Transformer-based Set Prediction for Object Detection|见 [Q19](#q19)|

### S 组 · 核心与基础文献 30 篇

|编号|年份|核对|论文|对读或边界|
|---|---|---|---|---|
|[S01](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S01.pdf)|2021|[文](https://arxiv.org/pdf/2108.06152)|Conditional DETR for Fast Training Convergence|见 [Q19](#q19)|
|[S02](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S02.pdf)|2022|库|DAB-DETR: Dynamic Anchor Boxes are Better Queries for DETR|见 [Q19](#q19)|
|[S03](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S03.pdf)|2022|库|DN-DETR: Accelerate DETR Training by Introducing Query DeNoising|见 [Q19](#q19)|
|[S04](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S04.pdf)|2023|库|DINO: DETR with Improved DeNoising Anchor Boxes for End-to-End Object Detection|见 [Q01](#q01) [Q03](#q03) [Q08](#q08)|
|[S05](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S05.pdf)|2023|库|Group DETR: Fast DETR Training with Group-Wise One-to-Many Assignment|见 [Q19](#q19)|
|[S06](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S06.pdf)|2023|库|DETRs with Hybrid Matching|见 [Q01](#q01) [Q06](#q06) [Q08](#q08) [Q09](#q09) [Q13](#q13) [Q19](#q19) [Q24](#q24) [Q25](#q25)|
|[S07](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S07.pdf)|2023|库|DETRs with Collaborative Hybrid Assignments Training|见 [Q19](#q19)|
|[S08](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S08.pdf)|2023|库|Align-DETR: Enhancing End-to-end Object Detection with Aligned Loss|见 [Q02](#q02) [Q07](#q07) [Q24](#q24) [Q35](#q35)|
|[S09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S09.pdf)|2024 ★|[文](https://arxiv.org/pdf/2410.13842)|D-FINE: Redefine Regression Task in DETRs as Fine-grained Distribution Refinement|见 [Q10](#q10) [Q12](#q12) [Q27](#q27)|
|[S10](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S10.pdf)|2014|[文](https://arxiv.org/pdf/1405.0312)|Microsoft COCO: Common Objects in Context|[Q23](#q23) · COCO 数据和标注背景。没有单独检验校准后的跨图排名。|
|[S11](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S11.pdf)|2021|库|Anchor DETR: Query Design for Transformer-Based Object Detection|见 [Q19](#q19)|
|[S12](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S12.pdf)|2021|库|Efficient DETR: Improving End-to-End Object Detector with Dense Prior|见 [Q01](#q01) [Q03](#q03) [Q19](#q19) [Q24](#q24) [Q29](#q29)|
|[S13](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S13.pdf)|2021|库|Fast Convergence of DETR with Spatially Modulated Co-Attention|[Q19](#q19) · 空间调制交叉注意力是收敛的另一干预，未与其他解释互斥。|
|[S14](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S14.pdf)|2018|库|Focal Loss for Dense Object Detection|[Q07](#q07) · 密集检测前景背景不均衡的原始损失背景，未在同一 DINO 版本替换 QFL。|
|[S15](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S15.pdf)|2019|库|Generalized Intersection over Union: A Metric and A Loss for Bounding Box Regression|[Q29](#q29) · 几何重叠与回归损失的定义，不直接刻画多标注者分歧。|
|[S16](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S16.pdf)|2020|库|Generalized Focal Loss: Learning Qualified and Distributed Bounding Boxes for Dense Object Detection|见 [Q07](#q07)|
|[S17](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S17.pdf)|2021|[文](https://arxiv.org/html/2103.14259v1)|OTA: Optimal Transport Assignment for Object Detection|[Q26](#q26) · 最优传输分配有不同的正例容量约束。|
|[S18](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S18.pdf)|2021|库|TOOD: Task-aligned One-stage Object Detection|[Q07](#q07) · 分类定位对齐同时改变分配和打分。|
|[S19](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S19.pdf)|2024|库|RT-DETRv2: Improved Baseline with Bag-of-Freebies for Real-Time Detection Transformer|见 [Q32](#q32)|
|[S20](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S20.pdf)|2024|库|YOLOv10: Real-Time End-to-End Object Detection|[Q04](#q04) · 双分配与端到端输出改变训练结构，另见排除项 X3。|
|[S21](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S21.pdf)|2016|库|Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks|[Q24](#q24) · 两阶段提案与 RoI 采样，正例的分母不同。|
|[S22](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S22.pdf)|2019|库|FCOS: Fully Convolutional One-Stage Object Detection|[Q07](#q07) · 锚点自由的密集预测与中心度，区别于查询级匹配。|
|[S23](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S23.pdf)|2021|库|Sparse R-CNN: End-to-End Object Detection with Learnable Proposals|[Q05](#q05) · 稀疏候选提供 N84 的起点，不能单独作为有无编码器的复现。|
|[S24](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S24.pdf)|2017|库|Deep Sets|[Q02](#q02) · 集合不变性理论不要求每个实例只能有一个训练正例。|
|[S25](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S25.pdf)|2019|库|Set Transformer: A Framework for Attention-based Permutation-Invariant Neural Networks|[Q17](#q17) · 集合注意力的表达能力不能直接推出去重效应。|
|[S26](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S26.pdf)|2020|库|An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale|[Q21](#q21) · 图像分类预训练规模变化，缺检测头级对照。|
|[S27](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S27.pdf)|2021|库|Swin Transformer: Hierarchical Vision Transformer using Shifted Windows|[Q11](#q11) · 层次骨干引入多级表示，不等于解码器读取多个层级。|
|[S28](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S28.pdf)|2021|库|DynamicViT: Efficient Vision Transformers with Dynamic Token Sparsification|[Q18](#q18) · 分类模型动态剪枝，监督和保留 token 的含义不同。|
|[S29](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S29.pdf)|2017|库|On Calibration of Modern Neural Networks|见 [Q23](#q23)|
|[S30](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S30.pdf)|2020|库|Gradient Surgery for Multi-Task Learning|[Q09](#q09) · 多任务梯度冲突提供可行解释，未测这些检测器的共享梯度。|

### R 组 · 原始收集 56 篇

|编号|年份|核对|论文|对读或边界|
|---|---|---|---|---|
|[R01](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R01.pdf)|2009|库|Stimulus type, level of categorization, and spatial-frequencies utilization: implications for perceptual categorization hierarchies|[Q16](#q16) · 人类分类层次与刺激类型。不是检测器消融。|
|[R02](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R02.pdf)|2017|库|Object Categorization in Finer Levels Relies More on Higher Spatial Frequencies and Takes Longer|[Q16](#q16) · 人类细粒度分类依赖的信息，与 TT100K 合并类别只能类比。|
|[R03](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R03.pdf)|2009|库|How many pixels make an image?|[Q20](#q20) · 极低分辨率识别的像素需求，指标不同。|
|[R04](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R04.pdf)|2016|库|Atoms of recognition in human and computer vision|[Q16](#q16) · 最小可识别图像块与目标尺度分桶的单位不同。|
|[R05](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R05.pdf)|2005|库|Optimal eye movement strategies in visual search|[Q32](#q32) · 人类视线调度，适用搜索机制类比。|
|[R06](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R06.pdf)|2021|库|Dynamic Resolution Network|见 [Q20](#q20)|
|[R07](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R07.pdf)|2020|库|Resolution Adaptive Networks for Efficient Inference|[Q20](#q20) · 分辨率自适应推理的分类对照，不能替代视频检测。|
|[R08](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R08.pdf)|2019|[文](https://arxiv.org/pdf/1902.02910)|AdaScale: Towards Real-time Video Object Detection Using Adaptive Scaling|见 [Q20](#q20)|
|[R09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R09.pdf)|2023|[文](https://cjig.cn/rc-pub/front/front-article/download/41947037/lowqualitypdf/%E5%B0%8F%E7%9B%AE%E6%A0%87%E6%A3%80%E6%B5%8B%E7%A0%94%E7%A9%B6%E7%BB%BC%E8%BF%B0.pdf)|小目标检测研究综述|[Q16](#q16) · 小目标综述，作为问题索引。|
|[R10](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R10.pdf)|2023|[文](https://arxiv.org/html/2207.14096)|Towards Large-Scale Small Object Detection: Survey and Benchmarks|[Q16](#q16) · 大规模小目标基准及综述，尺度定义与 COCO 不同。|
|[R11](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R11.pdf)|2015|库|Deep Residual Learning for Image Recognition|[Q05](#q05) · 残差骨干深度与 Transformer 编码器深度分开。|
|[R12](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R12.pdf)|2017|库|Attention Is All You Need|[Q17](#q17) · 注意力基础架构，不含目标检测的去重对照。|
|[R13](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R13.pdf)|2017|库|Feature Pyramid Networks for Object Detection|[Q11](#q11) · 单一图像输入可生成多层特征，须区分图像尺度与特征尺度。|
|[R14](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R14.pdf)|2018|库|An Analysis of Scale Invariance in Object Detection – SNIP|见 [Q20](#q20)|
|[R15](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R15.pdf)|2019|库|Learning Spatial Fusion for Single-Shot Object Detection|见 [Q11](#q11)|
|[R16](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R16.pdf)|2019|库|Fixing the train-test resolution discrepancy|见 [Q20](#q20)|
|[R17](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R17.pdf)|2020|[文](https://arxiv.org/pdf/2005.12872)|End-to-End Object Detection with Transformers|见 [Q04](#q04) [Q05](#q05)|
|[R18](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R18.pdf)|2021|[文](https://arxiv.org/pdf/2010.04159)|Deformable DETR: Deformable Transformers for End-to-End Object Detection|见 [Q12](#q12)|
|[R19](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R19.pdf)|2023|[文](https://arxiv.org/pdf/2303.07335)|Lite DETR: An Interleaved Multi-Scale Encoder for Efficient DETR|[Q18](#q18) · 分层交错更新与按分数筛 token 的稀疏规则不同。|
|[R20](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R20.pdf)|2023|库|DETRs Beat YOLOs on Real-time Object Detection|[Q03](#q03) · 表 5 的推理出口与训练深度需要分开，速度排名另见 X3。|
|[R21](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R21.pdf)|2024|库|Small Object Detection by DETR via Information Augmentation and Adaptive Feature Fusion|见 [Q16](#q16)|
|[R22](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R22.pdf)|2025 ★|库|TS-DETR: Multi-scale DETR for traffic sign detection and recognition|见 [Q16](#q16)|
|[R23](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R23.pdf)|2022|库|Sparse DETR: Efficient End-to-End Object Detection with Learnable Sparsity|见 [Q18](#q18)|
|[R24](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R24.pdf)|2024|库|DQ-DETR: DETR with Dynamic Query for Tiny Object Detection|见 [Q15](#q15)|
|[R25](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R25.pdf)|2018|[文](https://arxiv.org/pdf/1711.05187)|Dynamic Zoom-in Network for Fast Object Detection in Large Images|[Q32](#q32) · 放大决策与区域增益有关，不提供同一检测器的查询预算对照。|
|[R26](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R26.pdf)|2019|库|AutoFocus: Efficient Multi-Scale Inference|[Q14](#q14) · 跨尺度按区域细看与均匀切片的调用数不同。|
|[R27](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R27.pdf)|2020|[文](https://openaccess.thecvf.com/content_WACV_2020/papers/Uzkent_Efficient_Object_Detection_in_Large_Images_Using_Deep_Reinforcement_Learning_WACV_2020_paper.pdf)|Efficient Object Detection in Large Images using Deep Reinforcement Learning|[Q32](#q32) · 大图强化学习优化区域选择，奖励和单框置信度不同。|
|[R28](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R28.pdf)|2021|库|Selective region enlargement network for fast object detection in high resolution images|[Q14](#q14) · 选择性放大与全图切片的处理面积不同。|
|[R29](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R29.pdf)|2023|[文](https://arxiv.org/pdf/2106.10409)|AdaZoom: Towards Scale-Aware Large Scene Object Detection|[Q20](#q20) · 大场景自适应放大改变区域和比例，无法归为统一升分辨率。|
|[R30](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R30.pdf)|2021|[文](https://openaccess.thecvf.com/content/ICCV2021/papers/Thavamani_FOVEA_Foveated_Image_Magnification_for_Autonomous_Navigation_ICCV_2021_paper.pdf)|FOVEA: Foveated Image Magnification for Autonomous Navigation|[Q20](#q20) · 非均匀空间放大改变采样几何。|
|[R31](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R31.pdf)|2022|库|QueryDet: Cascaded Sparse Query for Accelerating High-Resolution Small Object Detection|见 [Q16](#q16) [Q34](#q34)|
|[R32](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R32.pdf)|2022|库|Slicing Aided Hyper Inference and Fine-tuning for Small Object Detection|见 [Q14](#q14)|
|[R33](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R33.pdf)|2023|[文](https://arxiv.org/pdf/2303.08747)|Cascaded Zoom-in Detector for High Resolution Aerial Images|见 [Q20](#q20)|
|[R34](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R34.pdf)|2026 ★|[文](https://www.mdpi.com/2072-4292/18/16/2680/pdf ; rewritten summary of https://mdpi-res.com/d_attachment/remotesensing/remotesensing-18-02680/article_deploy/remotesensing-18-02680.pdf?version=1786341866)|MRU-YOLO: Marginal-Utility-Guided Selective Local Re-Observation for Small-Object Detection in UAV Imagery|见 [Q14](#q14) [Q32](#q32)|
|[R35](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R35.pdf)|2026 ★|[文](https://arxiv.org/abs/2611.12657)|When Does Sliced Inference Pay Off? Resolution, Tiling and Dense Fusion for Small Object Detection|见 [Q14](#q14) [Q20](#q20)|
|[R36](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R36.pdf)|2026 ★|[文](https://arxiv.org/abs/2611.30770)|GRAIN: Shared-Budget Complementary Re-observation for Object Detection|见 [Q14](#q14) [Q32](#q32)|
|[R37](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R37.pdf)|2026 ★|[文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13808041/)|A Coarse-to-Fine Cascade for Fine-Grained Small-Object Traffic Sign Detection: Revisiting the Category-Granularity Bottleneck|见 [Q16](#q16)|
|[R38](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R38.pdf)|2016|[文](https://cg.cs.tsinghua.edu.cn/traffic-sign/0682.pdf)|Traffic-Sign Detection and Classification in the Wild|[Q16](#q16) · 交通标志数据与分类任务背景，比较类别集时保留原协议。|
|[R39](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R39.pdf)|2021|库|Detection and Tracking Meet Drones Challenge|[Q14](#q14) · 无人机检测和跟踪基准，保留划分与任务差异。|
|[R40](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R40.pdf)|2023|[文](https://openaccess.thecvf.com/content/ICCV2023/papers/Yuan_Small_Object_Detection_via_Coarse-to-fine_Proposal_Generation_and_Imitation_Learning_ICCV_2023_paper.pdf)|Small Object Detection via Coarse-to-fine Proposal Generation and Imitation Learning|[Q16](#q16) · SODA-D 与 SODA-A 涉及不同的候选生成与模仿学习。|
|[R41](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R41.pdf)|2023|库|When Does Confidence-Based Cascade Deferral Suffice?|见 [Q32](#q32)|
|[R42](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R42.pdf)|2023|库|Learning to Maximize Mutual Information for Dynamic Feature Selection|[Q32](#q32) · 动态特征选择使用互信息目标，目标函数不同于局部重看 AP。|
|[R43](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R43.pdf)|2020|库|TIDE: A General Toolbox for Identifying Object Detection Errors|[Q23](#q23) · TIDE 将检测错误按类型拆分，不能由一个 AP 值推回错误来源。|
|[R44](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R44.pdf)|2023|库|The Box Size Confidence Bias Harms Your Object Detector|见 [Q23](#q23)|
|[R45](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R45.pdf)|2020|[文](https://openaccess.thecvf.com/content_CVPR_2020/papers/Kirillov_PointRend_Image_Segmentation_As_Rendering_CVPR_2020_paper.pdf)|PointRend: Image Segmentation As Rendering|[Q32](#q32) · 分割边界点细化与检测框的重观察单位不同。|
|[R46](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R46.pdf)|2022|[文](https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136810689.pdf)|Differentiable Zooming for Multiple Instance Learning on Whole-Slide Images|[Q32](#q32) · 全切片多实例学习用图像袋监督，不能当二维框检测重复。|
|[R47](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R47.pdf)|2022|[文](https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136880353.pdf)|Dynamic Low-Resolution Distillation for Cost-Efficient End-to-End Text Spotting|[Q20](#q20) · 端到端文字识别还包含转录目标。|
|[R48](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R48.pdf)|2024|库|V*: Guided Visual Search as a Core Mechanism in Multimodal LLMs|[Q32](#q32) · 视觉搜索问答以答案正确性评价，跨任务旁证。|
|[R49](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R49.pdf)|2020|库|Glance and Focus: a Dynamic Approach to Reducing Spatial Redundancy in Image Classification|[Q32](#q32) · 图像分类的全局看图与局部聚焦，输出不是候选框集合。|
|[R50](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R50.pdf)|2021|库|Dynamic Neural Networks: A Survey|[Q32](#q32) · 动态网络综述，区分分配尺度和分配位置。|
|[R51](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R51.pdf)|2025 ★|库|Adaptive DETR: A framework with dynamic sampling points and feature-guided adaptive attention updates|见 [Q01](#q01)|
|[R52](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R52.pdf)|2026 ★|库|DG-DETR: Density-guided dynamic query detection transformer for efficient tiny object detection|见 [Q15](#q15) [Q33](#q33)|
|[R53](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R53.pdf)|2026 ★|[文](https://arxiv.org/html/2610.33430v1)|Dynamic Query as Budgeting for Tiny Object Detection|见 [Q15](#q15) [Q33](#q33)|
|[R54](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R54.pdf)|2026 ★|库|Look Again, Then Trust: Question-Conditioned Zooming for Low-Resolution VLM Inference|见 [Q32](#q32)|
|[R55](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R55.pdf)|2021|库|Multi-Scale Aligned Distillation for Low-Resolution Detection|[Q10](#q10) · 跨分辨率蒸馏同时改变师生输入尺度，难以分离特征模仿的效果。|
|[R56](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R56.pdf)|2026 ★|库|Adaptive Image Zoom-in with Bounding Box Transformation for UAV Object Detection|见 [Q20](#q20)|

[回到假设表](#assumptions) · [回到对读总表](#matrix)
