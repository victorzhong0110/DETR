# DETR 主流方法共同依赖哪些隐含假设？

《一种改进的 DETR 目标检测算法》选题研究笔记　·　2026 年 12 月 28 日

**最值得质疑的地方，是模型在不同阶段用什么证据做决定。** 训练时要判断哪条预测该向哪个标注学习，推理时要判断哪几条候选值得保留，评测时要判断哪条预测代表一个实例。这三种判断分别关乎学习收益、集合覆盖和最终正确性。一个框当前很准，不能保证把计算或监督给它最有价值。

## 范围和读法

以有监督、二维、框级实例检测为中心，覆盖原始 DETR、Deformable DETR、DAB、DN、DINO、混合监督、实时检测、分布回归及部分近期反例。开放词汇、切片、校准和级联决策用于考察适用边界。本文从原文的公式、方法与对照中归纳前提。下文的“假设”均为分析者的表述，作者明确写出的算法规则只作为推断依据。

核对了 [全文分支的 176 条清单](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/manifest.json)。按研究问题定向抽读，31 份仓库 PDF 取回后逐一校验 SHA-256。较大的文件另沿清单源链接查阅公开版本。文末列出实际引用的 36 篇及证据层级。没有对全部 176 篇逐页精读，也未做模型复现实验。数字均为原文报告，不能跨表直接排名。

## 一页总览

|层次|常被默认的前提|最容易看出问题的情形|
|---|---|---|
|任务 1|标注对参与监督的目标足够完整|漏标、遮挡、忽略区、未标类别|
|任务 2|一个实例可以由一个主要输出代表|同类目标紧邻、实例边界模糊|
|任务 3|单个标注框足以代表可接受定位|小框、模糊边界、标注者分歧|
|训练 4|当前匹配代价能指导后续学习|训练早期、分类与定位意见不一致|
|训练 5|减少匹配变化通常有益|两个近似等价的查询交换，或错误分工被固化|
|训练 6|额外正监督能迁移到最终检测分支|低质量辅助匹配、梯度冲突|
|推理 7|给定查询数能转化为足够多的独立检测|大量查询集中到少数显著实例|
|推理 8|单个候选的质量能指导整组选取|多个高分框提供相同证据|
|推理 9|早期特征足以决定后续去哪里看|最需要细节的目标在粗特征中没有响应|
|推理 10|更深层的结果适合作为浅层的学习目标|目标中途消失、换人、位置退化|
|评分 11|分数在同类不同条件下足够可比|框尺寸、遮挡、域偏移改变分数含义|
|研究 12|总体指标的提升支持所声称的机制|训练预算、查询数、排序与召回同时变化|

前 3 条最接近任务层共性。第 4–11 条依赖具体方法采用的操作，第 12 条约束我们如何读实验。每条都可在特定条件下成立，反例只限制结论的范围。

---

## 一、从真实场景到监督信号

### 1　漏标足够少，未匹配预测可以安全地接受负监督

**证据。** R17 §3.1 把目标集合补齐到查询数，未匹配位置接受空类监督。某些后续检测器用全零前景标签表达类似约束。S10 的实例标注流程明确处理了群体区域和目标存在性分歧。N57 Grounding DINO 中，何为相关目标又受到语言条件影响。

**隐含前提。** 在给定类别、标注规则和有效区域内，被当成负例的候选中，遗漏真实目标的比例和梯度影响足够小。未匹配还可能意味着同一目标已经由其他查询负责。这两种情况可能接受相近的分类监督，却需要不同的修正。

**怎么推翻。** 从完整标注训练子集随机隐藏一部分框，再按小目标或遮挡程度定向隐藏同等数量。保留完整验证集，统计隐藏实例附近的负分类梯度与召回。若定向漏标造成额外损失，便能说明漏标结构影响了学习。先排除 crowd 与 ignore 区域，避免把协议规定的忽略当成漏标。

### 2　每个有效实例都能选出一个代表，其他相似预测可以被压低

**证据。** R17 图 4 显示，在同一模型中给浅层输出加 NMS 能提升 AP，到了末层反而会误删真阳性。S06、S07、N43 允许训练期多份监督，推理时撤掉辅助分支。N02 和 N09 分别显式处理查询之间的竞争与重复抑制。

**隐含前提。** 给定图像证据，模型有能力区分“一个目标有两个候选”和“两个目标各有一个候选”。推理的唯一性是输出要求，只有这种可区分性才是经验假设。

**怎么推翻。** 对相同预测框重叠度、类别和尺寸，按标注归属分为同一实例和不同实例。比较逐层消失的重复框与同时丢失的邻近真目标。若去重率提高，密集区的第二个真目标却更常消失，就要报告这一代价。把两个目标都匹配得上的模糊候选单列。

### 3　一个标注框及其几何误差，足以描述定位质量

**证据。** R17 §3.1 使用坐标距离与 GIoU。S16 和 S09 通过边界分布表达定位不确定性，N21 进一步拆分坐标与偏移方向。这些方案依然需要一个评价参照。

**隐含前提。** 标注误差相对于目标尺度足够小，几何指标与任务效用足够一致。预测分布更精细，仍不能直接证明它反映了不同标注者的分歧。

**算例。** 两个同样大小的正方形仅水平错开 1 像素，边长为 w 时 IoU 为 (w−1)/(w+1)。边长 6 时为 0.714，边长 60 时为 0.967。同样的位移会让前者跌破 0.75。这个几何事实不证明小目标标注一定更差。

**怎么推翻。** 将重复人工标注与受控坐标扰动分开做，比较匹配翻转、AP50、AP75 和归一化中心误差。扰动只测敏感性，是否存在真实标注噪声还需独立标注佐证。

## 二、从当前预测到下一步学习

### 4　此刻最合适的匹配，也能产生有价值的学习信号

**证据。** R17 的匹配代价先决定预测与标注的对应关系，再计算损失。N68 图 2 展示分类强、位置弱的候选与另一候选形成多条优化路径。S08 明确分析分类与回归、不同层目标之间的错位。N07 改用可学习的软对应，仍需确定每个目标的误差如何分配。

**隐含前提。** 依据当前预测质量确定的责任分配，能在后续训练中降低检测风险。匈牙利算法能求出给定代价下的最优分配，这一性质没有涉及后续泛化误差。

**怎么推翻。** 固定模型状态，找出最优匹配与替代匹配总代价接近的样本。只改变这些样本的分配或软权重，保持训练批次、增强、步数与损失尺度一致。比较后续独立数据的损失和 AP。重算静态匹配只能展示歧义，不能测出另一条训练路径的收益。

### 5　匹配更稳定，意味着监督更一致

**证据。** S03 式 1–2 统计跨轮次每个查询匹配对象的变化。S04 加入对比去噪，N59 使用在线蒸馏处理不稳定性。对采用内容选取、动态排序的检测器，序号相同的查询可能来自不同图像位置。

**隐含前提。** 被统计的查询在两次观测间可比较，且变化往往意味着有害的监督冲突。一个完整输出集合即使完全不变，仅仅置换两个查询的编号，也会增加按编号计算的变化数。

**怎么推翻。** 固定图像和增强，同时记录槽位变化、按候选来源或几何对应对齐后的变化，以及实例定位变化。将变化拆成等价交换、更优候选接管、原有目标丢失。若主要是前两种，统一惩罚变化便缺乏依据。固定可学习槽位与动态 Top-K 的结果分开报告。

### 6　给同一目标更多正监督，能帮助最终负责它的分支

**证据。** S06 的辅助匹配、S07 的协同检测头、N36 的多路径训练与 N43 的训练期额外分支改变了监督的来源。N42 DEIM 表 6 中，在 RT-DETRv2-R50、36 轮和 Dense O2O 条件下，加 MAL 后 AP 从 53.6 到 53.9。D-FINE-L 同一对照从 54.2 到 54.6。

**隐含前提。** 额外监督提供的信息足够互补，而且共享参数的更新对主分支有益。上述表格支持监督质量也会影响结果，单靠它无法判定梯度冲突是原因。

**怎么推翻。** 固定正例数量，比较重复同一正例、多个相似候选、多个互补候选。控制每个目标的总损失权重，分别记录主分支 AP、收敛时间及共享层梯度夹角。只有辅助分支自身变好，不能证明共享有效。

## 三、有限计算如何分配给不同实例

### 7　查询数量足够时，大部分目标就有机会被独立表示

**证据。** R17 附录图 12 的合成网格实验固定了目标大小，改变可见实例数量。100 个查询在图中有 50 个实例时能全部检出，放满 100 个实例时平均只检出约 30 个。作者明确提醒，重复网格与同类实例数量都偏离训练分布。这个结果只能说明槽位足够不保证检出，不能确定失败源于竞争、特征或数量先验。

R24 表 6 还有更有用的对照。在 AI-TOD-V2 中，目标数处于 101–500 的图像上，DINO-DETR 和 DQ-DETR 的表列查询数均为 900，AP 分别为 31.6 和 33.7。差异无法由该组查询数单独解释，两个系统还同时改变了其他部件。R53 的预印本摘要也明确区分查询数量和具体选取。

**怎么推翻。** 对同一已训练模型、同一图像，在解码前、各解码层、最终输出分别计算最多能被不同预测覆盖的标注数。固定查询数改变选择规则，再固定规则改变数量。检查评测器的最大检测数是否截断结果，同时报告截断前覆盖和标准 AP。

### 8　选择单个高质量候选，通常就能得到一组有用的候选

**适用范围。** 这条只适用于按单候选分数进行 Top-K 或类似筛选的步骤。原始 DETR 的固定可学习查询不经过这一初始化操作，某些方法还显式考虑候选间的关系。

**证据。** S04 的混合查询初始化区分位置与内容。R20 §4.3 将定位与分类质量纳入查询选择，表 4 的 AP 从 47.9 到 48.7。N69 在密集候选中筛选不同候选，N02 按查询对调整交互，N20 又通过跨层支持修正评分。可见改进单框质量与减少候选重复是两条已经有人研究的路线。

**反例。** 假设解码前 A、B、C 的分数为 0.95、0.92、0.81。A 和 B 都只覆盖同一辆车，C 只覆盖另一辆车。选两个时，A+B 的分数和更高，A+C 覆盖的实例更多。若 B 在后续解码中能转向另一辆车或为 A 提供定位信息，这个反例就不能推出 A+C 的最终 AP 更高。

**隐含前提。** 同一个候选被选中的价值，不会因集合中已有谁而变化太多，或者解码器能修复早期选择的冗余。检验后一半，必须真正重新解码。

### 9　已有证据足以判断下一步去哪儿采样、给谁追加计算

**证据。** R18 围绕参考点学习稀疏采样位置，S02 用查询框的宽高调制空间注意力。R19 交替更新不同层级的特征。R25 和 R34 更直接地估算局部放大的检测收益，R41 从分类级联说明当前置信度与转交收益有不同条件。

**隐含前提。** 低成本信息中仍有足够的信号，能指向缺失细节所在的位置。参考点周围的采样和重新读取原图是不同操作，前者只能访问已有特征。

**怎么推翻。** 在相同像素或时延预算下，比较按置信度、按密度和均匀探索选择区域。用全切片 R32 作离线参照，找到整图漏检而局部检出的实例，再看选区覆盖它们的比例。把整图完全没有候选的实例单列。全切片也会引入边缘截断和误检，不能当作真值。

### 10　最终层平均更准，因此可以为浅层提供可靠指导

**证据。** R18 有迭代框精炼，S04 改变了跨层框更新的梯度路径，S09 图 3 的 GO-LSD 用末层定位分布指导前层。R20 表 5 中同一个六层模型的第 5、6 层 AP 分别为 53.0 和 53.1。这个均值差看不出哪些实例被救回，哪些实例已经丢失。

**隐含前提。** 教师输出对接受监督的具体目标可靠，且跨层对应足够稳定。迭代精炼本身并不要求每一层都单调变好。

**怎么推翻。** 追踪每个真实实例在相邻层的四类转移，分别是一直正确、由错转对、由对转错、一直错误。同时记录负责查询是否变化。若浅层正确而末层出错集中在遮挡目标上，继续比较无蒸馏、统一末层蒸馏、按可靠性筛选教师三种训练条件。只见到少量退化样本，尚不足以否定平均收益。

## 四、从单框评分到论文结论

### 11　同一类别下，不同图像和条件中的分数足以相互排序

**证据。** S08 和 N70 分别处理分类定位对齐与高质量排序。R44 表 5 中，DETR-R50 在 COCO 验证集上经训练集拟合的条件校准后，mAP 从 40.11 到 40.39。N21 进一步研究了不同坐标和方向的信息。N20 讨论无人机小目标上单条查询的几何证据不足。

**关键区分。** 计算某类 AP 需要同类检测的有效排序。若分数经过严格单调变换，且其他筛选和打分过程固定，排序可以保持不变，概率校准却会改变。固定阈值决策、跨图像分配计算和按分数选择 Top-K，对分数的要求不同。

**怎么推翻。** 在独立校准集上拟合映射，测试时固定框和类别。先做全局单调映射作对照，再做尺寸条件映射。比较各组可靠性、同类排序、AP 与固定误报数下的召回。若 AP 上升而框坐标完全没动，能确认排序产生贡献，不能据此宣称定位能力增强。

### 12　总体 AP 上升能支持作者给出的机制解释

**证据。** R43 TIDE 区分分类、定位、两者同时出错、重复、背景和漏检。N51 §5 对 DETR、Deformable DETR 和 DINO 的消融发现，不同架构对组件受损的敏感程度不同。R24 的完整系统比较和 N42 的同设置消融提供了不同强度的归因证据。

**隐含前提。** 预训练、增强、训练轮次、输入分辨率、查询数、评测截断等因素已足够可比，其他机制不足以解释观察到的变化。这是研究者提出机制解释时的前提。

**怎么推翻。** 先预言应当改善的中间量。例如声称缓解查询竞争，就应看到相同预算下独立覆盖增加、相邻实例误伤减少，且靠分数重排不能重现全部收益。若只有 AP 变好，保留性能结论，暂缓机制结论。TIDE 诊断最终错误，单靠它不能反推出错误发生在哪一层。

---

## 哪些具体设计已经有反例？

|看似共有的做法|文献里的反例或放宽条件|仍然需要解释的问题|
|---|---|---|
|所有 DETR 都靠离散匈牙利匹配|N07 学习软对应|如何把目标误差有效传给候选|
|一个实例在训练时只能有一个正例|S06、S07、N43 在训练中扩充监督|如何让额外信息帮助最终分支并控制重复|
|所有图都需要相同数量的查询|R24 调整查询数量|预算是否覆盖足够多的不同实例|
|所有候选都可独立评分|N02、N20、N69 显式使用候选或层间关系|已有证据是否改变另一候选的价值|
|边界只能回归为确定坐标|S09、S16 预测分布|单个标注框能否监督可接受的定位范围|
|所有目标都受固定类别表约束|N57 以文本为条件|当前任务下哪些目标算正例，哪些应忽略|

## 最值得先做的一次诊断

**在相同查询预算下，解码器能追回多少早期没有被独立覆盖的目标？** 这个问题可以同时检验第 7、8、10 条。建议从仓库已有的原始 DETR 做逐层分析，在有编码器候选选择的 RT-DETR 或 DINO 上再做等预算替换。无需先发明新模块。

### 分清三种数量

对每张图排除协议指定的忽略区域。令 G 为有效标注集合，S 为某阶段的候选集合，候选与标注的 IoU 达到阈值 τ 时连边。取一对一最大基数匹配，定义

$$
C_\tau(S)=\frac{\text{最多能由不同候选同时覆盖的标注数量}}{|G|}.
$$

先不考虑类别，再要求类别一致。建议分别看 τ 为 0.3、0.5、0.75。空标注图单列误报。该量只衡量阶段性的框覆盖，和标准 COCO AP 分开报告。原始 DETR 在解码前没有预测框，从第一个有框输出的层开始。

|测量|回答的问题|不能推出什么|
|---|---|---|
|查询数 K|有多少位置可用于预测|模型一定能找到 K 个实例|
|独立覆盖 C|有多少不同实例具备达标的候选框|候选会被排到足够靠前|
|最终 AP、召回、重复误检|最终检测是否可用|增益必然来自候选选择|

### 两步检验

1. **先观察。** 固定权重和输入，保存每层全部查询、分数、位置以及候选来源。比较同一实例在不同阶段是否被覆盖。最大匹配存在并列解时，先最大化匹配数，再最大化 IoU 总和，最后固定编号打破平局。对仍有歧义的个体单列，防止人为制造“换人”。
2. **再干预。** 对有候选筛选的模型，在同一 K 下比较原始 Top-K、去冗余选择、分数相近的随机替换。加入使用真值选取覆盖更广候选的离线对照，只用于诊断，并完整重跑解码器。它给出当前候选池内初始覆盖的可达参照，不能当作部署方法或最终 AP 上界。按图像配对比较差异，按尺寸、同类邻居距离和数量分层，报告图像级重抽样区间。

|观察结果|对选题的含义|
|---|---|
|初始覆盖差距很大，正常解码后差距消失|当前模型能补偿早期冗余，降低查询选择方向的优先级|
|同等 K 下初始覆盖提高，末层召回也提高，且重复误检未恶化|继续查哪些样本可从互补选择获益，和 N69、N02 对照|
|候选池本身就很少覆盖这些目标|先定位输入、编码器或候选框生成的问题|
|框覆盖变化很小，分数重排可重现大部分 AP 收益|先检验评分、排序和阈值，再评价表征的贡献|
|只增加 K 就重现收益|优先考察容量、成本与密度的关系，参照 R53|

### 已有工作划出的边界

“按密度改变查询数”已有 R24。“查询应有差异”已有 N69。“查询间要区分竞争与协作”已有 N02。N08 的预印本摘要还讨论了保留一对一分配时的查询协作。R53 已明确提出拆开数量与选取。以上概念都不足以直接宣称创新。**值得验证的是，在哪些条件下早期冗余会被修复，在哪些条件下它会变成最终漏检。** 若同等预算的干预没有稳定差异，就不把它当作主要改进方向。

## 对照阅读索引

以下编号沿用你仓库中的清单，点编号可打开该次提交中的 PDF。“仓库 PDF”表示直接读取且核对过校验值。公开版表示经清单源地址查阅的论文正文，排版与仓库版可能略有差异。摘要仅用于提示相邻工作，不能代替对照实验。

|编号|题名|本次证据来源|
|---|---|---|
|[N02](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N02.pdf)|Dual-R-DETR: Resolving Query Competition with Pairwise Routing in Transformer Decoders|仓库 PDF|
|[N07](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N07.pdf)|Beyond Hungarian: Match-Free Supervision for End-to-End Object Detection|仓库 PDF|
|[N08](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N08.pdf)|Match One, Learn with Graph: One-to-Graph Query Collaboration with Backward Sharing for Object Detection|[预印本摘要](https://arxiv.org/abs/2609.26092)|
|[N09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N09.pdf)|MDS-DETR: DETR with Masked Duplicate Suppressor|[公开版正文](https://arxiv.org/pdf/2605.23507)|
|[N20](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N20.pdf)|CLSC DETR: Reliable Candidate Ranking via Cross Layer Geometric Support for UAV Small Object Detection|仓库 PDF|
|[N21](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N21.pdf)|Rethinking Detection Calibration: A Coordinate and Direction Perspective|仓库 PDF|
|[N36](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N36.pdf)|Mr. DETR: Instructive Multi-Route Training for Detection Transformers|仓库 PDF|
|[N42](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N42.pdf)|DEIM: DETR with Improved Matching for Fast Convergence|仓库 PDF|
|[N43](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N43.pdf)|RT-DETRv3: Real-time End-to-End Object Detection with Hierarchical Dense Positive Supervision|仓库 PDF|
|[N51](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N51.pdf)|Detection Transformers Under the Knife: A Neuroscience-Inspired Approach to Ablations|仓库 PDF|
|[N57](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N57.pdf)|Grounding DINO: Marrying DINO with Grounded Pre-Training for Open-Set Object Detection|仓库 PDF|
|[N59](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N59.pdf)|OD-DETR: Online Distillation for Stabilizing Training of Detection Transformer|仓库 PDF|
|[N68](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N68.pdf)|Detection Transformer with Stable Matching|仓库 PDF|
|[N69](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N69.pdf)|Dense Distinct Query for End-to-End Object Detection|[公开版正文](https://arxiv.org/pdf/2303.12776)|
|[N70](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/N70.pdf)|Rank-DETR for High Quality Object Detection|[公开版正文](https://arxiv.org/pdf/2310.08854)|
|[R17](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R17.pdf)|End-to-End Object Detection with Transformers|[公开版正文](https://arxiv.org/pdf/2005.12872)|
|[R18](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R18.pdf)|Deformable DETR: Deformable Transformers for End-to-End Object Detection|[公开版正文](https://arxiv.org/pdf/2010.04159)|
|[R19](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R19.pdf)|Lite DETR: An Interleaved Multi-Scale Encoder for Efficient DETR|[公开版正文](https://arxiv.org/pdf/2303.07335)|
|[R20](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R20.pdf)|DETRs Beat YOLOs on Real-time Object Detection|仓库 PDF|
|[R24](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R24.pdf)|DQ-DETR: DETR with Dynamic Query for Tiny Object Detection|仓库 PDF|
|[R25](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R25.pdf)|Dynamic Zoom-in Network for Fast Object Detection in Large Images|[公开版正文](https://arxiv.org/pdf/1711.05187)|
|[R32](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R32.pdf)|Slicing Aided Hyper Inference and Fine-tuning for Small Object Detection|仓库 PDF|
|[R34](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R34.pdf)|MRU-YOLO: Marginal-Utility-Guided Selective Local Re-Observation for Small-Object Detection in UAV Imagery|[公开版正文](https://www.mdpi.com/2072-4292/18/16/2680/pdf)|
|[R41](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R41.pdf)|When Does Confidence-Based Cascade Deferral Suffice?|仓库 PDF|
|[R43](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R43.pdf)|TIDE: A General Toolbox for Identifying Object Detection Errors|[公开版正文](https://arxiv.org/pdf/2008.08115)|
|[R44](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R44.pdf)|The Box Size Confidence Bias Harms Your Object Detector|仓库 PDF|
|[R53](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/R53.pdf)|Dynamic Query as Budgeting for Tiny Object Detection|[预印本摘要](https://arxiv.org/abs/2610.33430)|
|[S02](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S02.pdf)|DAB-DETR: Dynamic Anchor Boxes are Better Queries for DETR|仓库 PDF|
|[S03](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S03.pdf)|DN-DETR: Accelerate DETR Training by Introducing Query DeNoising|仓库 PDF|
|[S04](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S04.pdf)|DINO: DETR with Improved DeNoising Anchor Boxes for End-to-End Object Detection|仓库 PDF|
|[S06](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S06.pdf)|DETRs with Hybrid Matching|仓库 PDF|
|[S07](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S07.pdf)|DETRs with Collaborative Hybrid Assignments Training|仓库 PDF|
|[S08](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S08.pdf)|Align-DETR: Enhancing End-to-end Object Detection with Aligned Loss|仓库 PDF|
|[S09](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S09.pdf)|D-FINE: Redefine Regression Task in DETRs as Fine-grained Distribution Refinement|[公开版正文](https://arxiv.org/pdf/2410.13842)|
|[S10](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S10.pdf)|Microsoft COCO: Common Objects in Context|[公开版正文](https://arxiv.org/pdf/1405.0312)|
|[S16](https://github.com/victorzhong0110/DETR/blob/7c209935c4e476326a6fb93083e245f1d2dfb78b/docs/papers/S16.pdf)|Generalized Focal Loss: Learning Qualified and Distributed Bounding Boxes for Dense Object Detection|仓库 PDF|
