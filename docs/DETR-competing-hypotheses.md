# DETR 竞争性假设清单

**相同的观测往往允许几种解释。下一次实验应让这些解释给出不同预测。** 本表覆盖 [现象清单](DETR-observations-and-anomalies.md) 的 50 条实验观察、39 条论文分歧和 14 条记录异常。依据 [27b085f](https://github.com/victorzhong0110/DETR/tree/27b085f08462f7538c56d8e7ed76417c8c10ebf8)，仅提出解释和判别设计，未产生新实验结果，未选定算法方向。

[可筛选 CSV](DETR-competing-hypotheses.csv) · [原始登记索引](DETR-run-index.md) · [原实验设计](DETR-low-cost-experiments.md) · [补充实验报告](DETR-recovery.md)

[层间回退与标签](#layers) · [排序与校准](#scores) · [查询与注意力](#query) · [尺度与融合](#scale) · [匹配与优化](#train) · [教师与迁移](#teacher) · [论文分歧](#papers) · [异常核查](#audit) · [判定规则](#rules)

### 怎样使用

- 点击编号回到原清单对应行。沿用原编号，后缀 A、B 区分本行解释。例如 F20-A 关注高分误报，F20-B 关注严格定位。原清单的实测值、分母和失败记录优先于这里的简称。
- **指标速查**　槽指模型用来预测物体的查询位置，GT 指真实标注，IoU 衡量框的重叠程度。命中按同类、IoU ≥ 0.50 一对一计数，另注的除外。TP、FP 分别指正确检测与误报。AP 综合不同召回水平下的精度，AP50 和 AP75 单看指定 IoU 门槛，APₛ 只看小目标。ECE 衡量各置信区间下预测概率与命中频率的偏差。
- **A 与 B 是候选主因，可以同时成立。** 干预只改变 A 对应因素后，若读数按 A 预测移动而 B 的关键预测落空，才提高 A 的相对可信度。两者都响应就报告各自贡献。两者都不响应，先检查干预是否生效、样本量和第三种解释，禁止强行二选一。
- 每条实测差异另保留共同解释 H0，即图像组成、种子、离散阈值或有限样本足以造成该差异。定义直接推出的恒等关系、已查明的软件异常不用统计假设包装。
- **资源列**标出主要判别步骤或当前缺少的材料。重放使用现有输出，前向需重新推理，局部更新只训练受限参数，原生训练需对应架构训练，新材料需另取数据、权重或同协议预测，取得后部分问题仍需训练，核表只复查原文。若所需槽号、未截断分数或外部缓存不可恢复，先登记缺口，再决定是否重算。资源类型不表示已经执行或获准执行。
- 在 CSV 中可按“类别”“资源或处置”“证据状态”筛选。Q 行的仓库对照多为相近现象，不能用作已经复现原论文的证明。X 行是证据核查，不能计入支持模型假设的次数。

## 哪些现象可以放在一起检验？

下表把相近的解释放在一起，方便找反例。各行先在各自原有条件下判定，再比较预测方向。不能把同一批预测多次计作复现。

|同一疑问|互相竞争的预测|什么结果会削弱第一种解释|
|---|---|---|
|目标消失是框没了，还是排名掉了？ F01–04、F17、F29、F49|几何退化应在取消输出限额后仍能看到。排名问题则应能从原候选中找回。|放开限额就能找回同类合格框，且原始最大 IoU 没有降低。须另核查一对一冲突。|
|重复减少为何不增益？ F16、F18–22、F24、F42|若重复占掉稀缺名额，收益应集中在名额少而冗余高的图。若主要删去低分尾部，则前排几乎不变。|已确认被删的重复位置靠前，补入者也有合格几何框，但独立命中仍不增加。此时再查错类与候选间干扰。|
|小目标为何更易受损？ F02、F07–08、F26、F34–36|若主因是几何敏感性，同样像素位移就应造成更大损失。若主因是监督暴露不足，固定几何后改配或拒绝仍会集中在小目标。|配平像素位移、初始 IoU 与拥挤度后，差异只在改变监督时出现。标注扰动和训练结果应分开报告。|
|读数接近能说明方法等效吗？ F31–32、F38–40、X11|若两种有效干预确实等效，干预强度充足时仍应落在实用等效带内。若对照实际相同或过弱，先应看到中间量几乎不动。|确认两臂能产生不同输入、更新和输出后，差异持续越过预设界限。若两臂计算相同，原实验没有回答这个问题。|
|某个模块是否必须搭配另一个模块？ F21、F47、Q10、Q34|真正互补应在同预算的四种开关组合中保留交互。若来自总监督量或样本构成，配平后交互应缩小。|同指标、同预算并跨种子复核后，交互落入预定等效带。覆盖与 AP 各算一次，不能共用区间。|

## 四个例子，怎样让两种解释真正分开

### 一　同样多的查询，为何命中变多，AP 却一升一降？　F18–F22

D64 上，按分数选槽时，动态配额比固定 50 槽多命中 8 个，AP 下降 0.7954。先去重再补足时，多命中 11 个，AP 上升 1.0347。四格都使用 3,200 个尾段查询。后一个格子是看过结果后补做的。

|固定同一批图与四组输出|若新增高分重复是主因|若定位质量改变是主因|
|---|---|---|
|按真值对齐前排误报，单列重复、错类、背景|损失主要出现在新增前排重复，去重后明显收窄|移除重复仍留有大部分差距|
|追踪两臂共同命中目标的 IoU，并比较 AP50、AP75 和更高门槛|共同目标的几何变化小，损失跨门槛出现|严格门槛的掉出更多，损失集中在几何退化的目标|
|交集槽上做框与得分的交叉回放，独有槽单列|替换得分更能恢复排序|替换框更能恢复高 IoU 命中|

交叉回放仅对身份可对齐的槽做。把同图同类但已换目标的槽单列。分数向量与框都发生变化时，先核对类别和坐标定义。真值干预只用于解释。**原有 [−0.71, 2.10] 个百分点区间属于覆盖交互**，不能用于 AP。AP 要在每次配对重抽中重算四格整组 AP，再求两条配额效应之差。若研究在线分配，还需在每次取样时重新应用分配规则，并在新图组上验证。

### 二　低 IoU 匹配被拒绝，究竟改变了什么？　F09、F34–F36、F43

[原实现](../local_controls.py) 在拒绝 131 项时，111 项是小目标。它同时移除正分类项、移除对应回归项、写入背景，并改变归一化分母。仅凭总体 AP 略升与 APₛ 略降，不能断定低质量标签有害。

先在同一模型状态和同一批数据上冻结匹配与拒绝名单，不重配。固定原有分母、其余样本权重和优化器状态，按下表比较单步的梯度与共同探针。多步版另查轨迹分叉，不能把各臂重新选出的不同目标当成同一批。

|对照|只改变什么|若效应主要出现在这里|
|---|---|---|
|保留 → 忽略|移除该槽正分类和回归监督，不加背景|先怀疑正监督缺失，再拆分类与回归|
|忽略 → 背景|仅对相同槽加入背景项|支持主动负监督压制，检查原真类分下降|
|背景固定分母 → 原动态分母|只恢复分母变化|支持剩余目标被重新加权|
|按 IoU 忽略 → 同图同尺度等量随机忽略|只换被忽略的对象，在可行范围内配平类别|若两者相近，削弱低 IoU 特有机制。若没有可交换对象，该组不判|

### 三　融合读数接近，输入有没有真正进入模型？　F31–F32

[融合实现](../depth.py) 将门控、对齐后的 C4 和通道增益相乘，通道增益从零开始。因此在第一步，检测损失经这条乘法路径对门控参数的直接梯度为零。这个结构事实只解释起点，不能直接解释第 32 步。

1. **先判输入价值。** 同一网格对比仅 C5、对齐 C4、图内错位 C4 与等参数 C5 支路。匹配增量范数，核对扰动是否传到编码器和检测输出。连输出都未改变时，不能裁决浅层信息有没有价值。
2. **再判学习条件。** 在同一初始门控下比较零增益、微小非零增益及先训练固定融合再解冻门控。保留同总步数和同起点对照，非零条件各自记录零步差。若只要增量可见，空间差异就出现，支持优化受阻。
3. **最后判空间选择。** 同一检查点替换为图均值、图内打乱和独立训练的共享标量。门控变得丰富但打乱无损，仍不足以支持按位置选择。现有约 0.000292 的增量相对范数使原打乱检验的区分力有限。

### 四　校准更好，为何误报没有变少？　F10–F15

对严格递增映射 g，保持相同精度与比较规则时，分数超过阈值和映射后的分数超过映射后的阈值是同一事件。V4000 的逐槽决策变化为零符合这个恒等关系。**真正待解释的是开发预算 0.5 次/图为何迁移成 0.7405 次/图。**

先在新开发图组复查误报定义与候选数。固定原预测的正负标签，把每图误报拆为各组“每图有效负槽数 × 该组负槽超阈率”之和。先换组权重，再换组内超阈率，反向次序也报告。若构成标准化后仍超额，再区分组内高分尾部漂移与拟合阈值本身的不稳定。对经过 NMS 或重新匹配的决策需重算，不能沿用固定标签。V4000 不再用于选择新阈值。


<a id="layers"></a>
## 逐层预测与标注

|问题与资源|解释 A 与预期|解释 B 与预期|怎样区分|
|---|---|---|---|
|[F01](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L25) **末层净增 19，仍丢 28**<br>重放|后层真正改善框。追回目标在全槽、忽略类别时也跨过 IoU 门槛。|后层主要重新打分。框早已合格，追回集中在原排名 51–100。|逐 GT 对比两层最大 IoU、真类名次和前 50 命中，按两种次序分别解除截断与类别限制，分别统计追回与丢失。|
|[F02](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L26) **小目标回退率 4.40%**<br>重放|尺寸放大了同等像素误差。控制近邻后，回退仍随输入像素变小而增加。|小目标更常挤在一起。配平密度和同类近邻后，尺度差明显缩小。|在第 3 层已命中的集合内按初始 IoU、类别、密度和近邻距离配对。比较像素位移及排名跌出率，缺共同取值范围则不判。|
|[F03](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L27) **15 个能靠扩槽找回，12 个无合格框**<br>重放|原槽定位漂移。第 3 层命中槽的 IoU 先下降，目标附近再无替代槽。|槽改追另一目标。邻居的 IoU 同时上升，原目标失去唯一代表。|追踪 12 个几何回退的逐层槽→GT 对应及次近目标，另将 15 个排名回退和 1 个类别回退分开。只作案例诊断。|
|[F04](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L28) **358 个目标两端都漏**<br>重放|持续缺乏几何候选。六层全槽的最佳 IoU 始终偏低。|候选短暂出现或被限额隐藏。中间层或低排名能找回同类合格框。|对每个目标记录首次出现层、持续层数和最佳排名。按几何从未达标、仅错类、同类短暂出现、仅低排名拆分，冲突单列。|
|[F05](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L29) **36.97% 的末层正确项曾在早期同槽双优**<br>重放|部分槽稳定地过度修正。预先固定某一早层，优势仍跨图复现。|从五层择优放大波动。只有事后取最佳层时比例才高。|保持末层 TP 分母与严格 IoU 门槛，逐层报告固定层双优率及五层并集。先锁定层号，再到独立图组复查，检查槽是否始终指向该 GT。|
|[F06](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L30) **类别放宽后命中增加**<br>重放|真实混淆集中在语义近邻，官方上位类比随机合并恢复更多。|类别越少越容易碰巧匹配，随机等规模分组能恢复相似数量。|锁定框与分数，按组大小和类别频次匹配置换标签分组。并报固定几何配对与重新匹配的增量。|
|[F07](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L31) **右移标注比左移更伤 AP75**<br>重放|预测框有系统性水平偏移，内区目标的有符号残差也偏向一侧。|边界裁剪和少数图驱动，去掉触边框或逐图剔除后不对称消失。|固定原配对，以框宽归一化中心残差，做对称位移曲线并拆分内区与边缘。翻转图像复测才能定位模型或数据来源。|
|[F08](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L32) **缩框比扩框损失更大**<br>重放|模型框相对标注偏大，固定中心、固定配对时扩框更接近预测。|裁剪、面积分组或改配造成差异，锁定这些条件后差距收窄。|先用互为倒数的缩放因子复核原 0.95/1.05 设置，再逐项放开裁剪、面积更新与重配。看宽高比值和配对 IoU。|
|[F09](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L33) **隐藏标注后大多数原正槽梯度反向**<br>重放|主要是标签从前景变背景的直接结果。冻结指派就能重现。|附近目标竞争决定哪些槽逃过反向。重新匹配只在拥挤区域明显吸收原正槽。|同一删除清单分别冻结其余指派与自由重配，比较原槽改配去向、真类梯度和同类近邻比例。分母固定为隐藏前的正槽。|

<a id="scores"></a>
## 排序、校准与输出限额

|问题与资源|解释 A 与预期|解释 B 与预期|怎样区分|
|---|---|---|---|
|[F10](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L40) **严格单调后 AP 不变，ECE 变差**<br>重放|变换把概率推离真实频率。Brier 分数与负对数似然也变差。|十个固定箱的边界放大了表面差异。换箱后 ECE 差不稳，连续评分几乎不变。|固定候选与正确性标签，比等宽、等频和预定多种箱数，并按图配对比较连续评分。保序导致的 AP 不变不参与裁决。|
|[F11](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L41) **全局分箱 ECE 很低，阈值召回为零**<br>重放|主要受分值离散限制。在临界箱内按原分数打破并列就恢复召回。|高分尾部本身区分力不足。即使用原始尾部分数，约束误报后召回仍低。|在拟合集固定严格阈值、临界箱随机接纳、箱内原序三种规则，到独立开发图报告实际误报和召回。原始分数已能召回，B 不能单独解释零召回。|
|[F12](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L42) **恢复箱内排序只救回全局分箱**<br>重放|尺寸专属映射造成跨尺寸倒序。同一尺寸内的顺序大体保留。|尺寸内也发生跨箱倒序，尤其在低样本箱回退到全局规则时。|按同类别 TP–FP 对统计同尺寸与跨尺寸逆序，区分是否回退。先只修尺寸内顺序，再对齐跨尺寸次序并重算 AP。|
|[F13](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L43) **加入偏置比只学斜率有效**<br>局部更新|存在共同的对数几率偏移。只学截距就能接近双参数模型，各组截距相近。|偏置主要吸收特定类别、尺度或背景占比。换组或重加权后截距与增益漂移。|在相同拟合数据比较只学截距、只学斜率、二者都学。固定类别和尺寸权重复核分组 BCE 与尾部误差。|
|[F14](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L44) **三种子整体 ECE 降，AP 相同**<br>重放|可靠性在多个分数段都改善，尤其在业务阈值附近。|海量低分负例主导均值，高分段校准仍差。|只在开发预测上冻结原始分数分层，比较各层校准残差和等层权重的 BCE。按原分数分组避免变换后成员改变。|
|[F15](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L45) **开发目标 0.5 次误报/图未迁移**<br>新材料|图像难度和目标密度构成改变。在共同分层内误报接近，标准化后差距收窄。|同一组内的负例高分尾部也漂移，重加权后仍超额。|对新的同协议图组冻结阈值，拆成每图有效负槽数与负槽超阈率，按场景、密度标准化。另重抽阈值拟合集估计小样本波动。|
|[F16](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L46) **NMS 去掉大量重复，AP 只增 0.09**<br>重放|被压制的大多是低分冗余项，几乎不改变有效排序。|删除高分误报和误删独立 TP 的收益相抵。|保留抑制链与原排名，分别回放只移除可归因重复项、再加入近邻误删两步。按分数段统计 TP、FP、AR，真值分类只用于诊断。|
|[F17](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L47) **前 50 的 AP 接近全槽，近邻仍受损**<br>重放|每图统一限额使高密度图先耗尽名额。相同总量按图调配可救回近邻。|近邻本身得分偏低。即使配平图内 GT 数、尺寸与类别，近邻仍更早被截断。|从同一末层全槽输出回放不同上限，测第二个目标首次进入的名次。另做等总量的密度分配，并对照同密度图中的孤立目标，不删解码器槽。|

<a id="query"></a>
## 查询与注意力

|问题与资源|解释 A 与预期|解释 B 与预期|怎样区分|
|---|---|---|---|
|[F18](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L56) **去重少 294 个重复，却少 1 个独立命中**<br>前向|补入的槽本来就没有更多几何潜力，第三层选完已经看不到净增益。|补入槽初期有效，但改变后续跨槽交互，原保留槽退化抵消了增益。|按原槽号分交集、移出、补入，比较第 3 层即时覆盖与第 6 层结果。用全槽尾段后再筛选对照真正删槽续算。|
|[F19](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L57) **K 为 25、50、75 时去重差值异号**<br>重放|小预算时冗余占用名额更贵，低 K 的收益在冗余高图上重复出现。|极少数拥挤图支配符号，换图组或阈值后次序消失。|对同一批图计算各 K 下去重与原规则的命中差，再比较这些差值、逐图剔除和初始冗余分层。原三组区间均跨零，须在新开发图复验。|
|[F20](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L58) **按密度分配多命中 8 个，AP 反降**<br>重放|新增高分重复或错类候选挤压精度，排序损失在宽松 IoU 下也出现。|新增命中主要贴着 IoU 0.5，原高质量框却退化，严格阈值受损更大。|按图及预算增减方向，分解前排 FP 类型、共同目标的 IoU 变化和各 IoU 档精度。锁定候选集后单独交换共同槽分数与框。|
|[F21](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L59) **去重后按密度分配，覆盖与 AP 同升**<br>重放|去重专门释放了密集图的有效槽，进入高配额后能保住不同实例。|AP 增益主要来自分数次序或个别类别，几何覆盖没有相应交互。|在四格中分别估计 AP 与覆盖的交互，按新旧目标和类别拆分。现有区间只针对覆盖，须另算 AP 区间。|
|[F22](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L60) **密度配额优于绝大多数随机分配**<br>重放|第三层候选数能预测多给 50 槽的边际价值。在相似目标数图内预测仍有效。|密度只代理目标数或图像难度。同组内置换配额后优势消失。|用每图 K75 减 K25 命中作响应，比较全局置换与密度以外协变量分层置换。另用独立批次重选分界，报告总预算。|
|[F23](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L61) **只看同槽比输出置零更差**<br>前向|同槽投影重复强化本槽，扰乱残差幅度。把幅度匹配到原始分布即可缓解。|错误的更新方向更关键。等范数仍差，换方向后损伤随方向变化。|同样切断跨槽通信，比较零向量、原同槽、范数匹配同槽及等范数随机方向。分层看层归一化前夹角、近邻损失与 AP。|
|[F24](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L62) **随机损伤 QKV 后重复增多而 AP 几乎不变**<br>前向|低置信候选先失去去重能力，高分预测仍稳定。|不同头或种子的正负变化抵消，当前掩码恰好不伤高分排序。|固定每层受损比例，配对重抽掩码，分别损伤 Q、K、V。观察高低分段重复和高分 TP 保留率的跨掩码波动。|
|[F25](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L63) **真值区域优先的命中低于响应排序**<br>前向|大框占满更新名额，小目标缺乏位置。逐目标保底会救回小目标。|上下文与逐层状态同步更重要。给目标保底后，留出周边更新仍有额外收益。|固定总更新数与可见键值，交叉比较逐目标配额和边界外上下文配额。单列无网格中心落入的目标。|

<a id="scale"></a>
## 多视图与特征融合

|问题与资源|解释 A 与预期|解释 B 与预期|怎样区分|
|---|---|---|---|
|[F26](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L70) **单窗利小伤大，落后强整图**<br>重放|小目标局部放大获益，大目标在裁剪边界被截断。损失集中在跨窗目标。|合并时跨视图分数不可比。未截断的整图大框也被窗内框压掉。|锁定窗口，在 NMS 前后分别追踪完整框、截断框与窗外框。重放保留整图大框的诊断对照，分别统计入围、被抑制和最终命中的数量。|
|[F27](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L71) **密度选窗命中更多，轮换 AP 更高**<br>重放|选窗找到了更多已有几何机会，新增框却只满足宽松阈值。|最高分或密度反复选中已有命中区域，造成高分重复。|同图四窗全部回放，按整图已覆盖与未覆盖目标分层，比较新增框 IoU、重复 FP 排名与不同阈值 AP。|
|[F28](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L72) **真值选窗仍有 45 张图净增为零**<br>重放|这些图无可新增目标，或四窗都缺合格框。|新增和丢失互相抵消。正负变化被净值隐藏。|逐图列出所有窗口的新增与丢失 GT 集合，分开整图已全中、尚有遗漏但无新增、存在等量替换三类。|
|[F29](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L73) **四窗命中超过强整图，总 AP 却低**<br>重放|原始高质量大框缺失，后处理无法恢复。|合并前有足够好框，只在统一排序、NMS 或前 100 截断时丢掉。|比较合并前候选的多阈值一对一覆盖、NMS 后覆盖和最终限额覆盖。若差距只在过滤后出现，削弱 A。|
|[F30](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L74) **像素相近，双调用中位耗时较短**<br>前向|两个较短序列减少编码器注意力开销，收益随 token 数平方和变化。|计时差主要来自读盘、缓存、算子形状或宿主负载。|同机固定线程、顺序平衡，分开读图、骨干、编码器、解码器及 NMS。用预解码同图复测，比较模块耗时与实际 token 数。|
|[F31](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L75) **固定加 C4，小目标 AP 只微升**<br>局部更新|C4 在当前网格上没有稳定的额外定位信息。|降采样、通道均值或过小增量抹掉了有效信息。|在相同网格和相近输出范数下对照真实、错位 C4 与等参数 C5 支路，另比较固定投影和可学习投影。只有对齐 C4 稳定领先才支持 B。|
|[F32](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L76) **门控几乎恒定，增量也极小**<br>局部更新|乘法耦合让门控收不到足够梯度。先建立非零增量后空间差异会增加。|仅两路局部范数不足以判断哪里需要 C4。增量充足后仍近常数，加入上下文才改变。|交叉改变增量起点和门控输入，记录梯度、增量范数、图内方差。把学得的门控做等均值替换和图内打乱，比较 APₛ。|

<a id="train"></a>
## 匹配与优化

|问题与资源|解释 A 与预期|解释 B 与预期|怎样区分|
|---|---|---|---|
|[F33](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L85) **未见精确并列，近似替代仍存在**<br>重放|同目标附近有多个可替代槽，换边几乎不影响其他 GT。|多个 GT 争夺同一槽，低成本替代涉及成串交换。|逐次禁用最优边，记录改配图的连通分量、受影响 GT 数、同类距离和几何差。分别报告总差与每个改配目标的差。|
|[F34](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L86) **换 −log p 后 95 个改配，52 个小目标**<br>重放|主要是类别代价相对回归项整体变大。重标定 −p 后可复制大部分改配。|对低概率尾部的非线性放大才关键。匹配整体尺度后，低概率目标仍偏离。|只用训练图确定尺度系数，对照 −p、缩放 −p、−log p，按原真类概率分位与尺寸比较同状态指派。|
|[F35](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L87) **拒绝 131 个匹配，其中 111 个是小目标**<br>局部更新|损伤来自移除困难正例。只忽略、不改背景也有相似损失。|主动写入背景负监督造成额外压制。忽略臂明显优于改背景臂。|从同一状态锁定拒绝清单、不重配，比较保留、忽略、改背景，先固定分类和回归分母。另做同尺寸等量随机忽略。|
|[F36](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L88) **改全批回归分母，APₛ 下降**<br>局部更新|密集图得到更大相对权重，更新方向转向拥挤图。|主要是空图占比、有效步长或裁剪差异，方向接近。|同状态重放逐图梯度，分离空图和不同框数。比较合成方向、范数和裁剪前后更新。仅匹配全局范数后再看差异。|
|[F37](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L89) **次优指派单步损失略好**<br>局部更新|替代监督更接近独立探针所需的梯度方向。|少数批次的随机配对造成微小差异，换探针后符号不稳。|锁定训练批与重置状态，轮换不重叠探针并估计训练更新和探针梯度的内积。未干预的三批单列作零差检查。|
|[F38](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L90) **32 个检查点只有 1 步可区分策略**<br>重放|冻结探针改动太小，极少产生候选切换。|固定阈值几乎全选，即使发生切换也没有选择余地。|先分开统计无候选、全选、全不选、部分选。仅在训练轨迹做阈值敏感性诊断。若候选充足且只有阈值变化能恢复对照，支持 B。|
|[F39](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L91) **引入置信指数，AP 差接近零**<br>重放|软目标不同却导出相近的实际更新，梯度归一化压缩差异。|更新确有差异，但逐类正斜率变换保留类内排序，AP 对变化不敏感。|对齐样本，比较目标值、裁剪前后梯度、参数距离和分数变化。再核查全局前 300 入围变化及不截断的类内排序。|
|[F40](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L92) **多种损失与权重加倍，AP 几乎相同**<br>局部更新|分类单目标整体加倍被裁剪和自适应优化抵消。|冻结表示与逐类仿射头限制可改变的排序，即使损失不同也难改变检测。|先比较 Focal 与两倍 Focal 的真实更新，再单独给同一组损失换成可改变实例排序的头。保持指派与框固定，查梯度和候选换入。|
|[F41](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L93) **槽标签冲突多，汇总梯度仍同向**<br>局部更新|共同易例或背景项主导，冲突槽在分类参数上确实相反。|共享偏置投影或回归分量掩盖局部差异，槽级标签冲突不等于参数冲突。|按共同正槽、冲突槽、其余背景拆分，分别算分类与回归梯度内积，再比较 logit 空间和共享参数空间。零范数不计余弦。|
|[F42](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L94) **守恒 k5 与 k1 命中数相同**<br>重放|额外正槽主要重复同一实例，原先漏掉的目标得不到有效候选。|两臂实际命中的 GT 不同，新增与丢失抵消。|先逐图比较命中集合的交集、各自独有的目标和重复集中度，再按真实有效 k 与每目标最佳 IoU 分层。只看总命中 613 无法区分。|
|[F43](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L95) **隐藏标签后 AP 略升，忽略负项也相近**<br>局部更新|减少正项或改变归一化起到轻微正则作用，随机等量减权可重现。|结果依赖被隐藏的是哪些类别与难例，换隐藏种子即反转。|固定样本顺序和损失分母，交叉使用多个隐藏清单与同尺度同类的等量减权对照。保留真值、删除和忽略分别报告。|
|[F44](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L96) **Dropout 早期落后，终点微升**<br>局部更新|正则化先拖慢拟合，后期在共同探针上逐渐追平并改善。|终点换序由掩码或 P32 少数图驱动，没有可重复交叉。|固定同一批探针、评估时关闭 Dropout，配对多种子，记录早期差、曲线面积、终点差及逐图影响。|
|[F45](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L97) **直接去编码器后 P32 AP 接近零**<br>局部更新|预训练解码器遇到统计和语义错位。对齐接口能挽回部分损失。|全局上下文计算不可由逐位置映射补足，只有恢复跨位置通信才改善。|先核对零步等价。等预算比较恒等、通道统计对齐、逐点适配、跨位置适配。两层解码另做单因素配对，原生深度结论需重训。|

<a id="teacher"></a>
## 教师与迁移

|问题与资源|解释 A 与预期|解释 B 与预期|怎样区分|
|---|---|---|---|
|[F46](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L104) **按 IoU 优选的教师未稳定胜过随机**<br>局部更新|末层 IoU 更高也可能给出相反的坐标更新方向，筛选标准与 L1 教学目标错位。|选择本身有效，但共享偏置把不同实例的更新抵消了。|同批同尺度固定名额，在训练图测教师与 GT 的坐标梯度夹角，再比较共享偏置与实例条件头。分开报告第 3 层和末层表现。|
|[F47](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L105) **编码器蒸馏单开略降，两处同开略升**<br>局部更新|颈部对齐减小了后续表征错位，使编码器监督从冲突转为协同。|两处同开只改变了总辅助梯度规模或裁剪频次，单种子交互偶然。|复用四格，另加总梯度范数匹配的单位置对照。比较共享参数上的梯度夹角、裁剪比例及跨种子的 AP 交互。|
|[F48](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L106) **等图等类配额下，混合代价筛选命中更少**<br>重放|两模型的几何一致包含共同错误，低代价并不代表可靠。|全局混合模型对不同尺度、密度的代价分布拟合失当。|冻结教师与视图，在独立开发部分拟合全局和分层模型。配平图、类、尺寸后查双模型同错率、精度及覆盖，审计标签不进入筛选。|
|[F49](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L107) **RT-DETR 限额 300→100 后仍掉 AP**<br>重放|全图跨类前 100 在逐类别评估前淘汰了有效长尾类别候选。|被淘汰项以同类弱目标为主，集中在高密度图。|保留原 300，比较跨类与逐类截断，记录掉出候选的类内名次、类别频次和密度。在同预算下用分层分配复查。|
|[F50](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L108) **编码器 8 位略降，解码器 8 位略升**<br>前向|不同模块的异常通道与误差传播导致真实敏感性差异。|权重相对扰动大小和少量近阈值框造成读数波动。|对齐相对误差或层输出扰动，比较同范数随机噪声、逐层舍入和逐层恢复。按图复核 4 位与 8 位，报告翻转样本。|

<a id="papers"></a>
## 论文分歧 01–10 · 查询、结构与损失

以下竞争解释针对原文中的差异。问题编号依次链接到原清单，在那里可继续查看文献对照和已有仓库读数。原表比较先排除基线、单位和任务定义不同。

[Q11–20](#lit2) · [Q21–30](#lit3) · [Q31–39](#lit4)

|问题与资源|解释 A 与预期|解释 B 与预期|怎样区分|
|---|---|---|---|
|[Q01](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L139) **混合查询选择增益变号**<br>原生训练|依赖排序掩码，切换掩码时优势随之变号。|依赖位置先验质量，固定位置与初始覆盖后变号消失。|同一两阶段架构交叉改变内容初始化和排序掩码，固定位置索引、K、LFT，再单独换位置来源。|
|[Q02](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L140) **置信反馈一增一减**<br>原生训练|在同一 IoU 指数下，置信反馈也会改变监督质量。|主要是 IoU 指数与排序衰减同时改变。|在原生头做 IoU 指数 1/0.75 × 置信指数 0/0.25，锁定衰减与重标定，再分别恢复。比较同指数条件差。|
|[Q03](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L141) **2 层与 6 层排名反转**<br>原生训练|强候选先验下额外迭代易过度修正。|训练日程和辅助损失总量决定了深层优化程度。|先配平辅助总权和预算，做候选先验强弱×层数，读早晚 AP 和逐层回退。另延长日程检查反转能否消失。|
|[Q04](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L142) **不同模型的 NMS 收益异号**<br>新材料|不同监督产生的高分重复比例不同。|密度、阈值和输出上限造成差异。|用同一图组和限额重放各模型的 NMS 开关。按高分重复与近邻分组，检查跨模型差是否随协议对齐消失。|
|[Q05](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L143) **编码器早期有害，后期有益**<br>原生训练|需要更久才学会有用的上下文关系。|学习率下降时点或每步成本造成表面交叉。|同源 0/6 层配对，同时画等步、等时和相同调度进度曲线，核对上下文扰动敏感性何时出现。|
|[Q06](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L144) **关闭 Dropout 的效应随日程改变**<br>原生训练|短程受拟合速度限制，长程受泛化限制。|混用了仅解码器和全网关闭两种干预。|同一训练内先固定位置对比早晚训练与验证差，再将开关范围扩至全 Transformer。|
|[Q07](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L145) **QFL 在 ATSS 与 DINO 中异号**<br>原生训练|质量目标与正样本分配方式相互作用。|负项权重和归一化改变了有效学习率。|在各框架内部对齐正负梯度量级，再单改分配规则。观察损失差是随权重校正消失，还是随分配方式变化。|
|[Q08](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L146) **DINO 与 H-DETR 小目标排名翻转**<br>新材料|训练实现细节改变了特征，统一评估仍翻转。|预处理、标签过滤或评价实现造成差异。|先把同一批预测送入两套评估器，再让同一权重走两条预处理。仍无法解释翻转才配对训练并单改冻结阶段等设置。|
|[Q09](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L147) **共享辅助监督何时伤主路**<br>原生训练|同槽收到互斥标签是主要原因，隔离查询即可恢复。|共享参数仍有梯度干扰，必须进一步拆头或拆层。|比较同槽共享、隔离查询但共享参数、隔离查询并拆分参数三组，保持总查询数和损失权重，检查梯度路径及撤掉辅助路后的主路 AP。|
|[Q10](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L148) **蒸馏换位置后变号**<br>原生训练|上游对齐会改善下游教师与学生的兼容性。|适配器容量和辅助损失强度才是差异来源。|同教师、同视图做颈部×编码器四格，加入相同容量和相同梯度量级的单位置臂，测交互是否保留。|

<a id="lit2"></a>
## 论文分歧 11–20 · 表征、计算与收敛

|问题与资源|解释 A 与预期|解释 B 与预期|怎样区分|
|---|---|---|---|
|[Q11](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L149) **预训练改变多尺度收益**<br>原生训练|掩码预训练已让深层携带细节，浅层边际信息少。|多层输入的投影或融合方式偏向某种预训练尺度。|固定解码入口和网格，比较两种预训练下增添特征层的条件差，再等容量对齐投影，测深层单独的细节可读性。|
|[Q12](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L150) **平均改善与个体退化并存**<br>重放|跨层更新确实损坏部分目标的最佳候选。|评价分母或代表槽变化让同槽退化被误读为集合漏检。|同图同时追踪固定槽、自由一对一匹配与前 K 三条轨迹。若只丢同槽，削弱实例整体丢失的解释。|
|[Q13](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L151) **分层监督被概括为降精度**<br>核表|引述选择了更强的分支基线，直接改变符号。|使用同一基线，训练轮数本身仍改变符号。|对相同方案逐轮列两种基线的差。原表已显示相对 1,800 查询基线均正，对分支才出现负、正、零，需注明参照与轮次。|
|[Q14](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L152) **切片与整图的相对优势反转**<br>前向|收益主要来自物体占用更多像素，强整图可替代。|局部视野改变背景干扰，等目标像素下仍有独立收益。|固定同一对象缩放比例、合并与限额，比较保留和遮去窗外上下文，再单独改缩放。AP50 和 AP 分列。|
|[Q15](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L153) **动态查询的数量与排序难归因**<br>新材料|数量决定覆盖上限，等 K 后规则差缩小。|给定数量下候选位置更重要，等 K 仍有差异。|同一检查点交叉改变 K 与排序，保持候选池和初始化，分报初始覆盖与最终 AP。原生选择不能用尾段筛选替代。|
|[Q16](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L154) **小目标更依赖分辨率还是类别**<br>新材料|增加浅层细节首先提升几何覆盖。|几何候选已存在，细粒度类别混淆是主要瓶颈。|在原标志数据上做高分辨率特征开关与细类、粗类、忽略类复评。固定框比较条件分类正确率与无类别覆盖。|
|[Q17](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L155) **自注意力的主要功能**<br>前向|跨槽竞争主要抑制重复，删除重复后精度差显著缩小。|注意力也改写定位和分类，即使无近邻仍会失准。|在稀疏单实例与拥挤图上分别复评。对照去重前后损失、最佳 IoU、真类分和同槽幅度干预。|
|[Q18](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L156) **少量 token 更新能否保精度**<br>原生训练|选择器能保留关键信息，等比例优于随机。|联合训练与参考基线解释了优势，直接套掩码无效。|同一已训练权重先换选择器，再将全量训练与稀疏训练交叉接入相同掩码。相对本体系全量模型算差。|
|[Q19](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L157) **收敛慢有多个可能来源**<br>原生训练|空间搜索未聚焦，改善初始覆盖后早期曲线改善。|监督稀疏或指派不稳定，即使初始覆盖相同也拖慢学习。|先对齐初始覆盖，独立改变空间先验和监督密度，另记录切换率。若只有中间量改善、曲线不动，削弱对应机制。|
|[Q20](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L158) **降分辨率有时更准**<br>原生训练|训练与推理目标像素匹配更重要，最优测试尺度随训练尺度移动。|背景噪声或冗余随下采样消失，特定场景对两种训练尺度都偏好低分辨率。|做训练尺寸×测试尺寸四格，按场景、尺寸预分层。视频以序列为组，记录等时对照。|

<a id="lit3"></a>
## 论文分歧 21–30 · 泛化、监督与协议

|问题与资源|解释 A 与预期|解释 B 与预期|怎样区分|
|---|---|---|---|
|[Q21](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L159) **额外预训练对大小目标不同**<br>原生训练|预训练改变了尺度相关表征，充分下游训练后差异仍在。|主要加快优化，延长下游训练后差异收敛。|同骨干分开比较随机起点、基础预训练和额外数据，先等下游预算再比较收敛终点，单列总成本。|
|[Q22](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L160) **少样本方法名次交替**<br>新材料|方法对标注量存在可重复的非单调依赖。|不同抽样清单、长尾类缺失或测试方差造成换位。|共用多套嵌套每类样本清单，配对比较 50、100、150-shot 的方法差及跨清单符号。|
|[Q23](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L161) **温度校准有时改变 AP**<br>重放|多类别概率归一化改变跨样本排序。|过滤、截断或并列处理改变进入评估的候选。|同框比较对最大标量做单调映射与对全部 logits 做温度变换，先冻结入围列表，再放开截断，逐项查逆序。|
|[Q24](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L162) **增加正例收益不单调**<br>原生训练|候选多样性先增加后饱和，后续只增加冗余监督。|正负权重或查询数随 k 同步变化才是主因。|固定槽数、每 GT 正项总重和每图负项总重，独立改变 k。对照同槽复制与新增空间候选，量化独立覆盖。|
|[Q25](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L163) **一对多加 NMS 的领先随轮次消失**<br>新材料|混合训练的一对一分支后期追上。|后处理阈值适合早期分数分布，后期错删更多。|同一系列检查点复评两路 NMS 开关和开发集预定阈值。若关闭后仍换位，再比较等训练时间的两路差。|
|[Q26](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L164) **替代匹配改善整体却伤小目标**<br>原生训练|匹配直接改变小目标获得有效监督的概率。|改变了表示、学习容量或分组构成，匹配本身不足以解释。|固定预测和代价先重放分组改配。再在同一表示上单换规则、同一规则下单换表示，测小目标监督覆盖及 APₛ。|
|[Q27](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L165) **末层是否适合教前层**<br>原生训练|优质教师只在目标对齐且更新方向正确时有效。|普通蒸馏的弱结果由梯度注入位置、时机或强度造成。|先核对原表与正文，再固定教师集合单换开始时点。另固定时点比较优选与等量随机，观察受教层与末层。|
|[Q28](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L166) **同一模块在雾天降、雨天升**<br>新材料|天气改变有效视觉线索，配平场景后差异仍在。|天气组混入不同时间、相机、类别和尺寸组成。|按场景或路段分组，同一前置配置开关模块，在共同支持区域配平后重算各天气 AP50。无重叠时不做归因。|
|[Q29](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L167) **旋转框加入角度后下降**<br>新材料|角度周期边界产生表示跳变，周期编码可恢复。|接近正方形的物体方向不可靠，周期化仍无益。|固定旋转回归目标和投影宽度，比较无角度、原角度与周期编码。按长宽比和距周期边界分组。|
|[Q30](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L168) **分类权重加倍随学习率变号**<br>原生训练|共享层的实际更新比例发生变化，重配学习率会消除差异。|分类与定位目标方向冲突，匹配步长后仍有反转。|在同一模型做权重×学习率四格，固定匹配代价，量化更新范数与方向，再用等步长对照。|

<a id="lit4"></a>
## 论文分歧 31–39 · 条件效应与迁移

|问题与资源|解释 A 与预期|解释 B 与预期|怎样区分|
|---|---|---|---|
|[Q31](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L169) **伪标签纯度下降，学生反而更好**<br>新材料|更高召回提供了稀缺实例与尺度覆盖。|筛选改变了错误类型或负项监督，非数量本身。|同一未标注池先等数量，再等类与尺度覆盖，单独比较未选项的忽略策略。独立标注只供审计，主读数为学生 AP。|
|[Q32](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L170) **学习选窗较整图提高约 3.28，较密度规则仅提高 0.035**<br>重放|密度规则已经覆盖多数有价值的窗口。两种规则常选到同一窗或相同新增目标。|学习规则找到更多独有目标，但合并、截断或前排误报抵消了优势。|同一批图按两种规则是否选同窗分组。比较合并前的独有命中、过滤后丢失及整组 AP，另列无一窗能获益的图。|
|[Q33](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L171) **更多查询出现平台甚至回落**<br>原生训练|几何候选已经饱和，增加查询只带来重复与排序干扰。|固定日程下更多查询未学好，延长训练可恢复。|原生训练多档查询数，并在各档延长训练，分别画初始覆盖、末层覆盖和 AP 曲线，固定输出预算，按步数和实际成本双报。|
|[Q34](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L172) **四格里单个模块贡献变号**<br>原生训练|另一开关提供必要互补信息，等容量时交互仍出现。|额外参数、总监督或训练预算不等，配平后交互消失。|分别在每篇论文的四格补等容量、等梯度或等时对照，跨种子测同一指标的差中差。三篇不合并。|
|[Q35](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L173) **VFL 的 AP50 升、AP75 降**<br>原生训练|高分候选更容易粗定位，但精定位排序变差。|目标分配与整套损失配方改变了框本身。|对照同一图同一目标的对应候选，固定框换分数，再固定评分换框，未配对项单列。锁定关系模块、匹配与损失归一化后复训，分报 AP50、AP75。|
|[Q36](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L174) **干净集与特定扰动的首尾排名互换**<br>新材料|模型对该类扰动存在结构相关敏感性，多个同类条件下可重复。|排名由特定评测设置、预处理或样本构成驱动。|只复评已有合法存档预测。统一预处理和评估口径，按图配对比较原始 AP、受扰 AP 与保留比例，按扰动条件分列。|
|[Q37](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L175) **模型大小与量化损失关系依算子改变**<br>新材料|不同模块的动态范围和异常值随规模变化。|算子实现的近似误差或校准集不匹配造成差异。|同一校准集、位宽和评估器逐模块替换，记录激活误差，再比较两个等价实现。权重舍入不覆盖非线性算子。|
|[Q38](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L176) **AP50 与 AP75、大小目标同时反向**<br>新材料|某些尺寸只改善精定位，另一些尺寸召回下降。|总表的两组边际量掩盖类别混合或排序变化。|统一评估器，给出尺寸×IoU 阈值的交叉表与同类目标配对残差，固定类别权重后再看方向。|
|[Q39](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L177) **大词表类别召回降而 AP 升**<br>新材料|类别间注意力让头部类挤掉尾部类。等候选预算下尾类掉出更集中。|词表规模与数据域、标签层级混杂，在同图扩词表时不再下降。|同一数据构造嵌套词表，固定共同类别分母与输出预算，配对开关类别注意力，分头尾类报告 ARC 与 AP。|

<a id="audit"></a>
## 记录异常与证据核查

本节区分已查明原因、可排除的解释和仍然缺证的情形。已定位的故障不再当作科学假设。

|记录与处置|解释 A|解释 B|核查依据或保留限制|
|---|---|---|---|
|[X01](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L117) **首次启动缺 torch**<br>已定位|环境导入失败。|模型加载或训练失败。|stderr 在导入处结束，未读数据。A 已定位，该次不能评价模型。|
|[X02](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L118) **镜像替代官方下载**<br>仍待外部核对|只是下载路径改变，图像内容相同。|同名同尺寸但重编码或内容发生变化。|现有指纹可核本次输入。取得独立官方副本后分别比较文件与解码像素指纹，未比对前不宣称字节等同。|
|[X03](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L119) **NMS 首图失败**<br>已修正|索引容器与向量索引不兼容。|筛选规则无有效候选。|异常栈定位到索引类型，修正类型后同规则可执行。失败项排除。|
|[X04](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L120) **并列重排越界**<br>已修正|循环终点未限制在开发集缓存。|开发集内缓存缺失。|缺失位置是第 257 张，限定 128–255 后重试成功。登记前计划文件名错误另记，不补造运行。|
|[X05](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L121) **SQLite 重建失败**<br>已修正|事件数组与进程号同名。|历史原始事件损坏。|原 JSON 可读，兼容字段后可重建。384 条进程号保持未知，不能把 NULL 当作 rank 0。|
|[X06](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L122) **留出分片只剩进度**<br>证据不足，已排除|完整结果已写出但未同步。|进程在写出完整评分前中止。|检查本地封存、写出记录与远端清单。仅见 410 条进度事件，无法判断中断发生在哪一步。原件保持 incomplete，仅完整重跑纳入评分。|
|[X07](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L123) **远端 k1 曾缺结束记录**<br>已恢复|本地完成但上传停在登记。|同一编号从未封存。|找回同一登记的原始封存且校验通过，支持 A。分叉工作树的早期快照不能再计一次。|
|[X08](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L124) **门控打乱首次失败**<br>已修正|随机种子类型不兼容。|打乱使学习数值发散。|异常发生在 NumPy 整数传入随机种子接口。修复类型后子运行完成，原失败不能计为发散。|
|[X09](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L125) **教师名额 478 对 479**<br>严格配额已补|不同更新轨迹使当步可选优质目标数量改变。|抽样过程未按计划执行。|原实现按各自轨迹求名额。逐步核对原事件可区分两者。现用参考轨迹逐批、逐尺度固定 478 项的重跑比较。|
|[X10](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L126) **保留事件 104 对 92**<br>原对照不可识别|两条轨迹分叉，随机臂可选池不足。|名额记录或读取不一致。|逐步核对参考配额、可用数与实际数。即使读写无误，固定轨迹也仅 1 步可选，现有闭环对照不等量。|
|[X11](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L127) **共享和隔离结果重合**<br>原对照不可识别|两种真实架构效果接近。|冻结副本使用相同张量与运算路径。|代码显示 dual 与 isolated 此处计算等价，支持 B。原生对照需确认掩码和梯度路径确实不同。|
|[X12](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L128) **曲线最后一点换样本**<br>已补共同分母|真实训练走势改变。|终点评价由 32 图换成 128 图带来构成差。|用 commonCurve 的共同 P32 终点与早期比较。保留 P128 作独立横向读数，不能拼接两条曲线。|
|[X13](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L129) **初版历史包缺 blob**<br>已恢复|实验原始文件损坏。|中间报告版本未进包。|缺失对象定位为报告中间版。v2 裸库恢复与 180 条源码树核对通过，保留初验日志。|
|[X14](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L130) **早期写停扫与未计时，后来有数据**<br>时序已区分|报告描述不同时间的研究状态。|旧记录被改写成预设检验。|按计划、登记时间及追加提交区分阶段。后补 K、计时及四格按探索处理，不倒推为早期已满足条件。|

<a id="rules"></a>
## 判定与停止规则

1. **同一问题只改变可识别的因素。** 每次登记主比较、主指标、分母、预期方向、最小有效差值与停点。先验证两臂原始输入、零步输出和干预强度。两个任务计算等价、候选池几乎不可选、或干预量趋近零，均记为不可识别。
2. **读数必须对应假设。** 一对一独立命中衡量集合覆盖，COCO AP 还反映类别、排序、定位门槛和评估器匹配。控制排序时保留原始未过滤项。控制框时保留类别与置信分数。分箱、阈值以及全图和逐类限额都须单独记录。命中不变时仍应核对是否换了目标。
3. **比较先配对，再讨论机制。** 以图像或不可拆分场景为抽样单位。共享同一批图的模型要使用同一组重抽索引，不能把槽当独立样本。训练种子与图像重采样分开报告。同一指标的交互按“条件一的干预差减条件零的干预差”计算。仅有一侧显著、或点估计一正一负，均不足以宣布反转。
4. **沿用[原方案](DETR-low-cost-experiments.md)的开发筛查口径。** 事件率主分母不足 100 个有效实例或相关事件不足 20 个独立图组时，不判群体方向。已有计划另有更具体的停点时照原记录说明。总体 AP 0.5 点、分组 AP 1 点、覆盖或错误率 1 个百分点、ECE 0.01、相对时延 10% 是筛查参考，不是统计显著性。等时检验与节时目标分开。新指标另作事前约定。
5. **保留负结果。** 方向符合但区间跨过实用界限，记为未决。只有有效干预下区间完全落入预先定义的等效带，才支持近似等效。若确证一个反例，只能否定“所有样本必然如此”。多组探索不能从中择优回写为预设确认。
6. **不要复用已经看过的留出结果。** D32、D64 嵌套在 D256 内。P32 嵌套在 P128 内，P128 属于 train2017。公开检测器可能见过这些样本。V4000 已用于既有校准确认。正式确认需新的独立材料。原论文协议缺失时停在原表，冻结探针只回答限定条件的问题。
7. **执行时另立计划。** 本文与 CSV 是同一份假设目录，并非已运行的实验。参考 [实验记录规范](../experiments/README.md) 和 [AGENTS.md](../AGENTS.md)，新对照、随机种子、分析与重试独立登记，关联父运行，保留未通过检查的原始证据。不要覆盖旧运行。

### 对照材料

CSV 的“关联运行ID”仅抄录原表本行直接引用的运行，去重后共 158 条。另有 22 条只在[取证与排除说明](https://github.com/victorzhong0110/DETR/blob/27b085f08462f7538c56d8e7ed76417c8c10ebf8/docs/DETR-observations-and-anomalies.md#L181-L186)中列出，涉及输入准备、等价检查、缓存和留出评分等。两部分合计对应索引的 180 条登记，包含失败和未完成项。缺少直接运行编号的文献问题按最后一列回查原文对照。

- [第一、二阶段](DETR-phase-1-2.md) 与 [第三至第五阶段](DETR-phase-3-5.md) 给出原始分母、对照协议与选型时间。
- [查询干预](../intervene.py)、[配额重抽](../allocation.py) 和 [交互重放](../quota_audit.py) 对应 F18–F25。图组固定与重新选分界是不同问题。
- [分类质量探针](../quality.py)、[多正例守恒](../mass.py)、[配对监督](../paired_heads.py)、[严格教师配额](../quota_teacher.py) 与 [权重舍入](../quant.py) 对应 F39–F50。特别注意可学习参数、前 300 项筛选与实际配额。
- [补充原表](https://github.com/victorzhong0110/DETR/blob/c08ce64a6bed2f0b341bb571b34823f8cc9a6564/docs/DETR-supplement-chatgpt-deepseek-2026-12-29.md) 另含两个无独立 Q 编号的核读项。N08 可在 Q09、Q34 下区分“前向图校准是反向共享的必要条件”和“仅总梯度量改变”，比较相同梯度量级下的前向校准×反向共享。N22 的 TT100K 数值表方向一致，附录措辞不足以构成排名矛盾，不再制造模型争议。
