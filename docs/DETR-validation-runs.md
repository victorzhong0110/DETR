# L01–43　逐次运行与证据

[判定总表](DETR-validation.md) · [全部登记](DETR-run-index.md) · [恢复说明](validation-history/README.md)

每个 L 编号对应一个检验方案，失败与重试各有独立登记。计划含来源、输入、反驳条件与预算，启动记录含完整命令、环境和源码树。批注按原文保留。原始流与逐步事件位于登记目录，摘要仅作导航。

## L01　F01–F05 Q12 竞争解释的最低成本判别（完成）

[20261229T160923Z-62337a4a1703](../experiments/runs/20261229T160923Z-62337a4a1703/) · 父记录 [20261228T194417Z-802e864d276b](../experiments/runs/20261228T194417Z-802e864d276b/) · [completed](../experiments/runs/20261229T160923Z-62337a4a1703/end.json) · [inconclusive](../experiments/runs/20261229T160923Z-62337a4a1703/notes/20261229T161120Z-8ac7e74edc83.json)

**设计**　D256 逐目标追踪。第3层前50遗漏后第6层找回，按原第3层全槽同类、跨类、无匹配分解。两端都漏以六层集合复查。末层双优逐层固定并比较并集。

**判据**　多数来自已存在的同类匹配才偏向排名，固定层过半覆盖并集才削弱仅事后择优。按图拆半检查。全槽未配上不等于没有合格候选。

**批注**　24/47 个追回者在第3层全槽已有同类匹配，8 个仅跨类，15 个无配对。358 个两端漏项中 218 个六层均未获无类别配对。固定第5层已有301/569，跨层择优仍扩大读数。不能把未配上写成无候选，下一步需原框。

[计划](../experiments/runs/20261229T160923Z-62337a4a1703/plan.json) · [启动](../experiments/runs/20261229T160923Z-62337a4a1703/start.json) · [输入](../experiments/runs/20261229T160923Z-62337a4a1703/inputs.jsonl) · [原始流](../experiments/runs/20261229T160923Z-62337a4a1703/streams/) · [过程事件](../experiments/runs/20261229T160923Z-62337a4a1703/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T160923Z-62337a4a1703/outputs/summary.json)

## L02　F07–09 F33 竞争解释的最低成本判别（完成）

[20261229T160925Z-7b1987e589c7](../experiments/runs/20261229T160925Z-7b1987e589c7/) · 父记录 [20261228T194535Z-9626cf03d142](../experiments/runs/20261228T194535Z-9626cf03d142/) · [completed](../experiments/runs/20261229T160925Z-7b1987e589c7/end.json) · [inconclusive](../experiments/runs/20261229T160925Z-7b1987e589c7/notes/20261229T161121Z-bebd90549fff.json)

**设计**　D256 指派冲突。每图最小总代价替代按涉及人数分组，固定每目标差≤0.13517。四份删除重计被吸收、未吸收与梯度符号。成对比较标注扰动改配。

**判据**　若近似替代多为单目标则削弱多目标连锁主导。反向若几乎覆盖未改配的删除槽，支持直接项。改配只查数量不能代替 AP。

**批注**　253 个非空图的最优替代中247个只改一个目标。阈值内99/105。四份隐藏名单未被其他目标接收者全反向，已改配仅6–8个。改配数量不能解析定位方向，缺开发集原框。

[计划](../experiments/runs/20261229T160925Z-7b1987e589c7/plan.json) · [启动](../experiments/runs/20261229T160925Z-7b1987e589c7/start.json) · [输入](../experiments/runs/20261229T160925Z-7b1987e589c7/inputs.jsonl) · [原始流](../experiments/runs/20261229T160925Z-7b1987e589c7/streams/) · [过程事件](../experiments/runs/20261229T160925Z-7b1987e589c7/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T160925Z-7b1987e589c7/outputs/summary.json)

## L03　F10–12 Q23 竞争解释的最低成本判别（完成）

[20261229T160928Z-075094abbe37](../experiments/runs/20261229T160928Z-075094abbe37/) · 父记录 [20261228T194520Z-e1915c8191c6](../experiments/runs/20261228T194520Z-e1915c8191c6/) · [completed](../experiments/runs/20261229T160928Z-075094abbe37/end.json) · [inconclusive](../experiments/runs/20261229T160928Z-075094abbe37/notes/20261229T161121Z-0c2367842d67.json)

**设计**　D256 后128图。与原分数比单调映射 Brier、BCE 和固定箱 ECE，验证标签一致。按同类跨图 TP/FP 查尺寸映射新逆序。全局最高箱以原阈值破并列。

**判据**　连续损失同向且配对区间不跨零削弱纯分箱解释。拆分同尺寸与跨尺寸的逆序率，区分逆序和打平。约束误报后恢复召回才支持并列解释。

**批注**　固定标签后单调变换Brier和BCE均变差，重抽差区间均正。原阈值在全局临界箱内破并列恢复481TP和63FP。尺寸映射同尺寸102/237296、跨尺寸5703/508198对逆序。仅诊断，不重选部署阈值。

[计划](../experiments/runs/20261229T160928Z-075094abbe37/plan.json) · [启动](../experiments/runs/20261229T160928Z-075094abbe37/start.json) · [输入](../experiments/runs/20261229T160928Z-075094abbe37/inputs.jsonl) · [原始流](../experiments/runs/20261229T160928Z-075094abbe37/streams/) · [过程事件](../experiments/runs/20261229T160928Z-075094abbe37/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T160928Z-075094abbe37/outputs/summary.json)

## L04　F13 F14 竞争解释的最低成本判别（完成）

[20261229T160930Z-0e11e6c950ff](../experiments/runs/20261229T160930Z-0e11e6c950ff/) · 父记录 [20261228T205035Z-74ff372f55c4](../experiments/runs/20261228T205035Z-74ff372f55c4/) · [completed](../experiments/runs/20261229T160930Z-0e11e6c950ff/end.json) · [inconclusive](../experiments/runs/20261229T160930Z-0e11e6c950ff/notes/20261229T161122Z-b77cbc227e18.json)

**设计**　P128 截距对照。前512张有效槽求固定斜率1的最优截距，后128张与原头、归档三种子正斜率加截距头比 BCE/ECE；原分数分层。

**判据**　相对原始 BCE 改善至少保留90%作为截距充分线索。查看高分段，既有V4000不重新评估。

**批注**　T512仅拟合截距−2.40583，P128的BCE从0.11939到0.05642，三种子双参数约0.0573。高分段也改善。闭式一维求根与历史优化器不同，不能断言单参数更好，未用留出集。

[计划](../experiments/runs/20261229T160930Z-0e11e6c950ff/plan.json) · [启动](../experiments/runs/20261229T160930Z-0e11e6c950ff/start.json) · [输入](../experiments/runs/20261229T160930Z-0e11e6c950ff/inputs.jsonl) · [原始流](../experiments/runs/20261229T160930Z-0e11e6c950ff/streams/) · [过程事件](../experiments/runs/20261229T160930Z-0e11e6c950ff/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T160930Z-0e11e6c950ff/outputs/summary.json)

## L05　F16 F17 Q04 竞争解释的最低成本判别（完成）

[20261229T160933Z-766c69d83503](../experiments/runs/20261229T160933Z-766c69d83503/) · 父记录 [20261228T194419Z-9d13bcd6c50f](../experiments/runs/20261228T194419Z-9d13bcd6c50f/) · [completed](../experiments/runs/20261229T160933Z-766c69d83503/end.json) · [inconclusive](../experiments/runs/20261229T160933Z-766c69d83503/notes/20261229T161122Z-eaf16c929ef2.json)

**设计**　D256 NMS 与限额。先按全量排序的槽追踪 NMS 去掉的前排比例，再在后128图有效贪心标签拆 TP 和 FP。截断按 GT 数分层。

**判据**　若被去掉者超过九成不在前10且 TP 很少，偏向尾部。固定标签删除不等于重新匹配或对 AP 的因果分解。

**批注**　NMS0.7删除10123项，仅576项在前10。后128图冻结标签删除5TP和4914FP。支持尾部占多数，不能推断误报净AP贡献。需重新匹配。

[计划](../experiments/runs/20261229T160933Z-766c69d83503/plan.json) · [启动](../experiments/runs/20261229T160933Z-766c69d83503/start.json) · [输入](../experiments/runs/20261229T160933Z-766c69d83503/inputs.jsonl) · [原始流](../experiments/runs/20261229T160933Z-766c69d83503/streams/) · [过程事件](../experiments/runs/20261229T160933Z-766c69d83503/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T160933Z-766c69d83503/outputs/summary.json)

## L06　F18 F23–25 Q17 Q18 竞争解释的最低成本判别（完成）

[20261229T160935Z-946b7c9643eb](../experiments/runs/20261229T160935Z-946b7c9643eb/) · 父记录 [20261228T201806Z-93b9474fb853](../experiments/runs/20261228T201806Z-93b9474fb853/) · [completed](../experiments/runs/20261229T160935Z-946b7c9643eb/end.json) · [inconclusive](../experiments/runs/20261229T160935Z-946b7c9643eb/notes/20261229T161122Z-f4702d3da615.json)

**设计**　D64 或前32图。用第三层已配对代表槽检验新加入、被移除者，追踪第六层同一 GT 得失。比较固定前10槽在注意力干预后保留数。对照编码器几何网格覆盖与命中。

**判据**　第3层代表槽净增才削弱候选无增量，不能等同删槽后重配。真值覆盖不低而命中更低削弱只需覆盖假设。

**批注**　去重替换970槽，新增中7个为第三层同类匹配代表，移出39个。尾段后新增5、丢6。损伤QKV后前10原槽保留260/320；真值优先网格覆盖191低于响应196。缺干预方向和网格保底对照。

[计划](../experiments/runs/20261229T160935Z-946b7c9643eb/plan.json) · [启动](../experiments/runs/20261229T160935Z-946b7c9643eb/start.json) · [输入](../experiments/runs/20261229T160935Z-946b7c9643eb/inputs.jsonl) · [原始流](../experiments/runs/20261229T160935Z-946b7c9643eb/streams/) · [过程事件](../experiments/runs/20261229T160935Z-946b7c9643eb/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T160935Z-946b7c9643eb/outputs/summary.json)

## L07　F19–22 Q15 Q33 竞争解释的最低成本判别（完成）

[20261229T160938Z-5ce82327fe7a](../experiments/runs/20261229T160938Z-5ce82327fe7a/) · 父记录 [20261229T052236Z-71839a1dc7f0](../experiments/runs/20261229T052236Z-71839a1dc7f0/) · [completed](../experiments/runs/20261229T160938Z-5ce82327fe7a/end.json) · [inconclusive](../experiments/runs/20261229T160938Z-5ce82327fe7a/notes/20261229T161123Z-6b41bf88103d.json)

**设计**　D64 配额两因素。固定低高各32张，精确 GT 数分层置换，高低内可交换图和收益分别记录。三个K逐图删除。四格覆盖和近邻逐图并列。

**判据**　10000次分层后尾频仍低于0.05才削弱纯GT数量代理。若去一图符号可归零则削弱符号稳健性。覆盖不外推AP。

**批注**　GT数精确分层，仅33图可交换。两种规则达到原结果4446和3703次/10000。固定K25逐图删除仍正，50和75可反转。非部署对照，不能将覆盖变成AP结论。

[计划](../experiments/runs/20261229T160938Z-5ce82327fe7a/plan.json) · [启动](../experiments/runs/20261229T160938Z-5ce82327fe7a/start.json) · [输入](../experiments/runs/20261229T160938Z-5ce82327fe7a/inputs.jsonl) · [原始流](../experiments/runs/20261229T160938Z-5ce82327fe7a/streams/) · [过程事件](../experiments/runs/20261229T160938Z-5ce82327fe7a/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T160938Z-5ce82327fe7a/outputs/summary.json)

## L08　F26–30 Q14 Q32 竞争解释的最低成本判别（完成）

[20261229T160940Z-ae4b40107367](../experiments/runs/20261229T160940Z-ae4b40107367/) · 父记录 [20261229T032803Z-39e6899e7d53](../experiments/runs/20261229T032803Z-39e6899e7d53/) · [completed](../experiments/runs/20261229T160940Z-ae4b40107367/end.json) · [inconclusive](../experiments/runs/20261229T160940Z-ae4b40107367/notes/20261229T161123Z-30c709878bf0.json)

**设计**　D64 五个选窗结果。同图同GT集合分解净零，单窗增减与截断重叠。分调用顺序复核逐图耗时比。

**判据**　同数不同集合直接反驳无交换。截断富集只提示关联。两种顺序均更快削弱单纯顺序解释，缺分段计时不判算子。

**批注**　净零的45张所选窗口均未交换命中身份，42张原来已全中。所有窗中有1张存在未被选的新增目标。截断121个既有命中无丢失。两种顺序耗时比中位0.895与0.971。缺模块计时。

[计划](../experiments/runs/20261229T160940Z-ae4b40107367/plan.json) · [启动](../experiments/runs/20261229T160940Z-ae4b40107367/start.json) · [输入](../experiments/runs/20261229T160940Z-ae4b40107367/inputs.jsonl) · [原始流](../experiments/runs/20261229T160940Z-ae4b40107367/streams/) · [过程事件](../experiments/runs/20261229T160940Z-ae4b40107367/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T160940Z-ae4b40107367/outputs/summary.json)

## L09　F31 F32 Q11 竞争解释的最低成本判别（完成）

[20261229T160942Z-ce27f862a3a8](../experiments/runs/20261229T160942Z-ce27f862a3a8/) · 父记录 [20261229T031458Z-01e593c48d54](../experiments/runs/20261229T031458Z-01e593c48d54/) · [completed](../experiments/runs/20261229T160942Z-ce27f862a3a8/end.json) · [inconclusive](../experiments/runs/20261229T160942Z-ce27f862a3a8/notes/20261229T161124Z-63bc4232766c.json)

**设计**　P128 融合。按步比较零增益后门控、增益、共享头梯度，单列空间项。与C5及固定支路比较预测变化。

**判据**　第一步门控梯度为零、随后长期弱提示优化耦合。若持续为零查断路。没有改起点与输入不归因空间价值。

**批注**　门控梯度首步0，之后中位7.77e−5。探针框坐标平均变化约0.055像素。支持干预弱，不排除输入特征不足，需等幅起点。

[计划](../experiments/runs/20261229T160942Z-ce27f862a3a8/plan.json) · [启动](../experiments/runs/20261229T160942Z-ce27f862a3a8/start.json) · [输入](../experiments/runs/20261229T160942Z-ce27f862a3a8/inputs.jsonl) · [原始流](../experiments/runs/20261229T160942Z-ce27f862a3a8/streams/) · [过程事件](../experiments/runs/20261229T160942Z-ce27f862a3a8/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T160942Z-ce27f862a3a8/outputs/summary.json)

## L10　F34–36 竞争解释的最低成本判别（完成）

[20261229T160945Z-4382f2203cc6](../experiments/runs/20261229T160945Z-4382f2203cc6/) · 父记录 [20261229T051710Z-b76181e3d13e](../experiments/runs/20261229T051710Z-b76181e3d13e/) · [completed](../experiments/runs/20261229T160945Z-4382f2203cc6/end.json) · [inconclusive](../experiments/runs/20261229T160945Z-4382f2203cc6/notes/20261229T161124Z-33e22d86d39c.json)

**设计**　T128 冻结探针记录。各臂同批，核对拒绝数与目标大小，比较两种归一化回归梯度方向；第1步为同状态。对拒绝掩码算仅改分母的倍率。

**判据**　方向偏转说明单纯步长不足。仅量化拒绝构成和权重，不能说明小目标性能变化由谁造成。

**批注**　原小目标111/303被拒，其他20/581。44张受影响，剩余回归权重倍率中位1.25。第一步回归梯度余弦0.9893，后续不同状态不可作单因素解释。

[计划](../experiments/runs/20261229T160945Z-4382f2203cc6/plan.json) · [启动](../experiments/runs/20261229T160945Z-4382f2203cc6/start.json) · [输入](../experiments/runs/20261229T160945Z-4382f2203cc6/inputs.jsonl) · [原始流](../experiments/runs/20261229T160945Z-4382f2203cc6/streams/) · [过程事件](../experiments/runs/20261229T160945Z-4382f2203cc6/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T160945Z-4382f2203cc6/outputs/summary.json)

## L11　F37 F38 X10 竞争解释的最低成本判别（完成）

[20261229T160947Z-39b775d7247c](../experiments/runs/20261229T160947Z-39b775d7247c/) · 父记录 [20261228T205126Z-c00fdf74cd62](../experiments/runs/20261228T205126Z-c00fdf74cd62/) · [completed](../experiments/runs/20261229T160947Z-39b775d7247c/end.json) · [inconclusive](../experiments/runs/20261229T160947Z-39b775d7247c/notes/20261229T161125Z-c1a01fd226ba.json)

**设计**　8批与32检查点。原单步配对差逐批删一。可选池按规模与阈值四分，固定轨迹扫所有不同间隔的可区分步数上限。逐步重算随机可用数。

**判据**　单图候选时不因阈值改善。若上限低于半数则不支持只改阈值。单步样本不足不评群体。

**批注**　32步19步无候选，12步全选，只有1步部分选，扫阈值最多6步。闭环随机可选不足12步共少12项，支持池不足。单步5批干预仍不足推断。

[计划](../experiments/runs/20261229T160947Z-39b775d7247c/plan.json) · [启动](../experiments/runs/20261229T160947Z-39b775d7247c/start.json) · [输入](../experiments/runs/20261229T160947Z-39b775d7247c/inputs.jsonl) · [原始流](../experiments/runs/20261229T160947Z-39b775d7247c/streams/) · [过程事件](../experiments/runs/20261229T160947Z-39b775d7247c/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T160947Z-39b775d7247c/outputs/summary.json)

## L12　F39 F40 Q02 Q07 Q30 Q35 竞争解释的最低成本判别（完成）

[20261229T160950Z-21aad22fd6dd](../experiments/runs/20261229T160950Z-21aad22fd6dd/) · 父记录 [20261229T031937Z-4a0a7eb12ac6](../experiments/runs/20261229T031937Z-4a0a7eb12ac6/) · [completed](../experiments/runs/20261229T160950Z-21aad22fd6dd/end.json) · [inconclusive](../experiments/runs/20261229T160950Z-21aad22fd6dd/notes/20261229T161125Z-da1eb67a4535.json)

**设计**　RT 32步。同批比较目标、梯度裁剪前后、参数变化，核对前300按类和框的集合与类内顺序。

**判据**　加倍前确为两倍且裁剪后相对差小于0.001支持裁剪抵消。参数明显不同而类内无逆序支持排序限制。只看共同候选。

**批注**　两档软目标变化后参数距离0.168和0.160，入围换953和995个，所有共同项同类严格逆序为0。加倍损失裁后差异未过近等阈值，不能写成被裁剪完全抵消。

[计划](../experiments/runs/20261229T160950Z-21aad22fd6dd/plan.json) · [启动](../experiments/runs/20261229T160950Z-21aad22fd6dd/start.json) · [输入](../experiments/runs/20261229T160950Z-21aad22fd6dd/inputs.jsonl) · [原始流](../experiments/runs/20261229T160950Z-21aad22fd6dd/streams/) · [过程事件](../experiments/runs/20261229T160950Z-21aad22fd6dd/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T160950Z-21aad22fd6dd/outputs/summary.json)

## L13　F41 F42 Q09 Q24 X11 竞争解释的最低成本判别（完成）

[20261229T160953Z-a8f6729100db](../experiments/runs/20261229T160953Z-a8f6729100db/) · 父记录 [20261229T031152Z-b908af59211a](../experiments/runs/20261229T031152Z-b908af59211a/) · [completed](../experiments/runs/20261229T160953Z-a8f6729100db/end.json) · [inconclusive](../experiments/runs/20261229T160953Z-a8f6729100db/notes/20261229T161125Z-25014ee444a7.json)

**设计**　32批与P128。分解主辅梯度在分类、背景、回归上的内积。核查双臂状态。重建守恒 k 的同类命中身份和冗余。

**判据**　若分类余弦反向而全向量正则支持掩盖。命中同数时另查逐例等同或替换。须复现原命中数。

**批注**　分类平均余弦−0.0308，回归+0.5129，整体+0.5181。等价副本状态相同。守恒k5相对k1新增5丢5，证实净值掩盖替换。未检验原生训练独立性。

[计划](../experiments/runs/20261229T160953Z-a8f6729100db/plan.json) · [启动](../experiments/runs/20261229T160953Z-a8f6729100db/start.json) · [输入](../experiments/runs/20261229T160953Z-a8f6729100db/inputs.jsonl) · [原始流](../experiments/runs/20261229T160953Z-a8f6729100db/streams/) · [过程事件](../experiments/runs/20261229T160953Z-a8f6729100db/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T160953Z-a8f6729100db/outputs/summary.json)

## L14　F43–45 Q03 Q05 Q06 竞争解释的最低成本判别（完成）

[20261229T160955Z-338f819309fe](../experiments/runs/20261229T160955Z-338f819309fe/) · 父记录 [20261228T201819Z-c535523b0ec1](../experiments/runs/20261228T201819Z-c535523b0ec1/) · [completed](../experiments/runs/20261229T160955Z-338f819309fe/end.json) · [inconclusive](../experiments/runs/20261229T160955Z-338f819309fe/notes/20261229T161126Z-fa3670321f51.json)

**设计**　P128与固定P32。核对隐藏掩码与受影响槽，按图查忽略项和保留项。只比较共同32图各步命中得失及槽类别变化。

**判据**　若终点收益只来自一图不支持普遍改善。命中变化不代表AP交叉。对直接删层仅量化损伤。

**批注**　隐藏88个，忽略臂实际忽略277个背景槽。Dropout终点共同P32丢4增0。去编码器零步177降7。指标和干预强度不同，仍缺独立种子。

[计划](../experiments/runs/20261229T160955Z-338f819309fe/plan.json) · [启动](../experiments/runs/20261229T160955Z-338f819309fe/start.json) · [输入](../experiments/runs/20261229T160955Z-338f819309fe/inputs.jsonl) · [原始流](../experiments/runs/20261229T160955Z-338f819309fe/streams/) · [过程事件](../experiments/runs/20261229T160955Z-338f819309fe/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T160955Z-338f819309fe/outputs/summary.json)

## L15　F46 X09 Q27 竞争解释的最低成本判别（完成）

[20261229T160957Z-a177476e2370](../experiments/runs/20261229T160957Z-a177476e2370/) · 父记录 [20261229T031220Z-6a037a600e17](../experiments/runs/20261229T031220Z-6a037a600e17/) · [completed](../experiments/runs/20261229T160957Z-a177476e2370/end.json) · [inconclusive](../experiments/runs/20261229T160957Z-a177476e2370/notes/20261229T161126Z-fb147aa26807.json)

**设计**　T128 教师配额。在相同步、尺度下比对优选、原随机和三条严格随机实际数量，并对 P128 第三层与末层独立命中配对。

**判据**　原名额漂移若由各自轨迹优质池大小解释，削弱抽样错误。若优选不能同时胜过等量随机，削弱稳定优选占优。

**批注**　优选478和原随机479仅一个批次面积格不同，来自各自轨迹优质池。严格随机三次名额逐格一致，第3层均与优选605相同，末层优选615，三随机614/613/613。少数实例不证明有效。

[计划](../experiments/runs/20261229T160957Z-a177476e2370/plan.json) · [启动](../experiments/runs/20261229T160957Z-a177476e2370/start.json) · [输入](../experiments/runs/20261229T160957Z-a177476e2370/inputs.jsonl) · [原始流](../experiments/runs/20261229T160957Z-a177476e2370/streams/) · [过程事件](../experiments/runs/20261229T160957Z-a177476e2370/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T160957Z-a177476e2370/outputs/summary.json)

## L16　F47 Q10 Q34 竞争解释的最低成本判别（完成）

[20261229T161000Z-2ffdbcdf9fca](../experiments/runs/20261229T161000Z-2ffdbcdf9fca/) · 父记录 [20261229T032650Z-8954f76b3954](../experiments/runs/20261229T032650Z-8954f76b3954/) · [completed](../experiments/runs/20261229T161000Z-2ffdbcdf9fca/end.json) · [inconclusive](../experiments/runs/20261229T161000Z-2ffdbcdf9fca/notes/20261229T161126Z-8b2b73d725a1.json)

**设计**　DC5 四格。相同步起点核对监督位置梯度相加残差、两增量夹角与裁剪，后续轨迹只描述。

**判据**　若第一步增量方向并非相同，则排除只做同方向放大这一强说法。未等范数重训不归因AP。

**批注**　首步两增量方向余弦−0.402，四格均32步裁剪，第一步叠加残差7.26e−8。反对纯同向放大，未配平梯度或复验跨种子。

[计划](../experiments/runs/20261229T161000Z-2ffdbcdf9fca/plan.json) · [启动](../experiments/runs/20261229T161000Z-2ffdbcdf9fca/start.json) · [输入](../experiments/runs/20261229T161000Z-2ffdbcdf9fca/inputs.jsonl) · [原始流](../experiments/runs/20261229T161000Z-2ffdbcdf9fca/streams/) · [过程事件](../experiments/runs/20261229T161000Z-2ffdbcdf9fca/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T161000Z-2ffdbcdf9fca/outputs/summary.json)

## L17　F48 F49 Q31 竞争解释的最低成本判别（完成）

[20261229T161002Z-4d4fc615702a](../experiments/runs/20261229T161002Z-4d4fc615702a/) · 父记录 [20261229T031315Z-4d4bccbe6a69](../experiments/runs/20261229T031315Z-4d4bccbe6a69/) · [completed](../experiments/runs/20261229T161002Z-4d4fc615702a/end.json) · [inconclusive](../experiments/runs/20261229T161002Z-4d4fc615702a/notes/20261229T161127Z-e7c2cf6ed88e.json)

**设计**　D64 教师与限额。固定图和类的筛选对比按小与非小分解，量化代价筛选与同类一致。300降100重查逐图命中差、掉出类内名次和密度。

**判据**　两规模皆低则削弱单靠尺寸构成。无删项到GT映射时不把类内排名当有效目标。

**批注**　等图等类条件下三个阈值混合筛选在大小两组都少命中；3806保留项有2280与另一模型同类。300降100的8个净损失中7个来自至少10个目标的图。未追踪有效掉出项类别。

[计划](../experiments/runs/20261229T161002Z-4d4fc615702a/plan.json) · [启动](../experiments/runs/20261229T161002Z-4d4fc615702a/start.json) · [输入](../experiments/runs/20261229T161002Z-4d4fc615702a/inputs.jsonl) · [原始流](../experiments/runs/20261229T161002Z-4d4fc615702a/streams/) · [过程事件](../experiments/runs/20261229T161002Z-4d4fc615702a/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T161002Z-4d4fc615702a/outputs/summary.json)

## L18　F50 Q37 竞争解释的最低成本判别（完成）

[20261229T161004Z-09c8db349c1b](../experiments/runs/20261229T161004Z-09c8db349c1b/) · 父记录 [20261229T051854Z-8ca71b7d82dc](../experiments/runs/20261229T051854Z-8ca71b7d82dc/) · [completed](../experiments/runs/20261229T161004Z-09c8db349c1b/end.json) · [inconclusive](../experiments/runs/20261229T161004Z-09c8db349c1b/notes/20261229T161127Z-5cf39a496b95.json)

**设计**　P128 舍入。对同图同槽比较两个模块相对扰动、最大输出偏差、按图绝对命中得失和符号，给出配对区间。

**判据**　多个位宽输出方向同向仅支持传播线索，未等误差不宣称固有敏感。

**批注**　8位与4位编码器的逐图最大误差中位数均更高，8位解码器仅4图有新增。只比较权重舍入，没匹配总误差或评整数执行。

[计划](../experiments/runs/20261229T161004Z-09c8db349c1b/plan.json) · [启动](../experiments/runs/20261229T161004Z-09c8db349c1b/start.json) · [输入](../experiments/runs/20261229T161004Z-09c8db349c1b/inputs.jsonl) · [原始流](../experiments/runs/20261229T161004Z-09c8db349c1b/streams/) · [过程事件](../experiments/runs/20261229T161004Z-09c8db349c1b/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T161004Z-09c8db349c1b/outputs/summary.json)

## L19　Q13 Q14 Q15 Q34 Q35 竞争解释的最低成本判别（完成）

[20261229T161005Z-535d8a3e3173](../experiments/runs/20261229T161005Z-535d8a3e3173/) · 父记录 [20261228T193653Z-84b59fce3dd0](../experiments/runs/20261228T193653Z-84b59fce3dd0/) · [completed](../experiments/runs/20261229T161005Z-535d8a3e3173/end.json) · [inconclusive](../experiments/runs/20261229T161005Z-535d8a3e3173/notes/20261229T161128Z-3d811bbd6779.json)

**设计**　文献原表。逐项重读原表单元，按基线和另一开关重新计算差值及交互，核对原小数。

**判据**　同轮换参照即可改符号支持基线选择，固定参照仍可变则同时记录。不同数据集不合并。

**批注**　已逐格复算14组差值。Q13参照改变和训练时长均可改变符号。Q34交互分别2.58、1.81、−3.10。仅核对已提取原表，未复现实验。

[计划](../experiments/runs/20261229T161005Z-535d8a3e3173/plan.json) · [启动](../experiments/runs/20261229T161005Z-535d8a3e3173/start.json) · [输入](../experiments/runs/20261229T161005Z-535d8a3e3173/inputs.jsonl) · [原始流](../experiments/runs/20261229T161005Z-535d8a3e3173/streams/) · [过程事件](../experiments/runs/20261229T161005Z-535d8a3e3173/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T161005Z-535d8a3e3173/outputs/summary.json)

## L20　F06 Q16 竞争解释的最低成本判别（完成）

[20261229T161007Z-129dadcdfa22](../experiments/runs/20261229T161007Z-129dadcdfa22/) · 父记录 [20261228T201819Z-c535523b0ec1](../experiments/runs/20261228T201819Z-c535523b0ec1/) · [completed](../experiments/runs/20261229T161007Z-129dadcdfa22/end.json) · [inconclusive](../experiments/runs/20261229T161007Z-129dadcdfa22/notes/20261229T161128Z-222665ad335a.json)

**设计**　T128 800/1333。用100槽匹配，同一真值框集合固定细类、官方上位类、忽略类别、按标注频率四分组内随机置换上位类归属1000次。

**判据**　超过等规模置换的97.5%分位才支持语义特异恢复；不可外推到路标。

**批注**　T128细类799、官方上位类800、无类801。1000份分层置换239份达到官方。仅2个恢复机会，不能据此否定类别语义。

[计划](../experiments/runs/20261229T161007Z-129dadcdfa22/plan.json) · [启动](../experiments/runs/20261229T161007Z-129dadcdfa22/start.json) · [输入](../experiments/runs/20261229T161007Z-129dadcdfa22/inputs.jsonl) · [原始流](../experiments/runs/20261229T161007Z-129dadcdfa22/streams/) · [过程事件](../experiments/runs/20261229T161007Z-129dadcdfa22/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T161007Z-129dadcdfa22/outputs/summary.json)

## L21　F07 F08 竞争解释的最低成本判别（完成）

[20261229T161010Z-f885b670beb7](../experiments/runs/20261229T161010Z-f885b670beb7/) · 父记录 [20261228T201819Z-c535523b0ec1](../experiments/runs/20261228T201819Z-c535523b0ec1/) · [completed](../experiments/runs/20261229T161010Z-f885b670beb7/end.json) · [inconclusive](../experiments/runs/20261229T161010Z-f885b670beb7/notes/20261229T161129Z-1f9eb93af3a9.json)

**设计**　T128 800/1333。固定原同类0.50配对。仅内区不裁剪，按框宽左右5%、以1.05和倒数对称放缩，统计配对IoU与0.75跨越；逐图重抽。

**判据**　左右或扩缩均值差在内区仍同向、区间不跨零才削弱纯边界解释。非 COCO AP。

**批注**　612个内区固定配对，平移与缩放两种平均IoU差的图像重抽区间均跨零。未按原开发集重算AP或更新标签。

[计划](../experiments/runs/20261229T161010Z-f885b670beb7/plan.json) · [启动](../experiments/runs/20261229T161010Z-f885b670beb7/start.json) · [输入](../experiments/runs/20261229T161010Z-f885b670beb7/inputs.jsonl) · [原始流](../experiments/runs/20261229T161010Z-f885b670beb7/streams/) · [过程事件](../experiments/runs/20261229T161010Z-f885b670beb7/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T161010Z-f885b670beb7/outputs/summary.json)

## L22　F34 竞争解释的最低成本判别（完成）

[20261229T161013Z-252334bcc402](../experiments/runs/20261229T161013Z-252334bcc402/) · 父记录 [20261228T201819Z-c535523b0ec1](../experiments/runs/20261228T201819Z-c535523b0ec1/) · [completed](../experiments/runs/20261229T161013Z-252334bcc402/end.json) · [inconclusive](../experiments/runs/20261229T161013Z-252334bcc402/notes/20261229T161130Z-2795a2a6f9ed.json)

**设计**　T128 800/1333。同一批预测，与−p、−log p比。用每目标跨槽代价标准差中位比拟合统一倍率，分半交叉拟合，复查换槽一致率。

**判据**　若缩放−p复现−log p过半改配且额外改配不过半，才支持尺度主导。低分尾部另看基线概率。

**批注**　T128换−log p改42个，放大−p改104个，重现26个且额外改配过多。低概率组26/26发生改配。单一倍率未能复制，分辨率与动态轨迹均不同。

[计划](../experiments/runs/20261229T161013Z-252334bcc402/plan.json) · [启动](../experiments/runs/20261229T161013Z-252334bcc402/start.json) · [输入](../experiments/runs/20261229T161013Z-252334bcc402/inputs.jsonl) · [原始流](../experiments/runs/20261229T161013Z-252334bcc402/streams/) · [过程事件](../experiments/runs/20261229T161013Z-252334bcc402/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T161013Z-252334bcc402/outputs/summary.json)

## L23　F35 F36 F43 竞争解释的最低成本判别（完成）

[20261229T161014Z-f2f41b41bc66](../experiments/runs/20261229T161014Z-f2f41b41bc66/) · 父记录 [20261228T201819Z-c535523b0ec1](../experiments/runs/20261228T201819Z-c535523b0ec1/) · [completed](../experiments/runs/20261229T161014Z-f2f41b41bc66/end.json) · [inconclusive](../experiments/runs/20261229T161014Z-f2f41b41bc66/notes/20261229T161130Z-d65b9ce49cf9.json)

**设计**　T128 800/1333。单个冻结状态精确分解改背景的正监督移除、负监督增加、分母恢复。对照同图同尺度随机等量忽略。按四图一批比较分类偏置及框logit偏置梯度。

**判据**　比较各步增量范数与完整改动方向投影，只有多数批次大于竞争项才支持即时主因；不推32步AP。同批检查回归改权方向。

**批注**　同一冻结状态12个受影响批次，去正项10次最大，分母2次，改背景0次。各分量中位投影约0.84、0.00012、0.16。只检验即时共享偏置梯度，事件少，不能归因端点。

[计划](../experiments/runs/20261229T161014Z-f2f41b41bc66/plan.json) · [启动](../experiments/runs/20261229T161014Z-f2f41b41bc66/start.json) · [输入](../experiments/runs/20261229T161014Z-f2f41b41bc66/inputs.jsonl) · [原始流](../experiments/runs/20261229T161014Z-f2f41b41bc66/streams/) · [过程事件](../experiments/runs/20261229T161014Z-f2f41b41bc66/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T161014Z-f2f41b41bc66/outputs/summary.json)

## L24　F37 竞争解释的最低成本判别（完成）

[20261229T161016Z-bb4a4c0f5dd6](../experiments/runs/20261229T161016Z-bb4a4c0f5dd6/) · 父记录 [20261228T201819Z-c535523b0ec1](../experiments/runs/20261228T201819Z-c535523b0ec1/) · [completed](../experiments/runs/20261229T161016Z-bb4a4c0f5dd6/end.json) · [inconclusive](../experiments/runs/20261229T161016Z-bb4a4c0f5dd6/notes/20261229T161131Z-9ca666c98e54.json)

**设计**　固定8个已存单步头 × P128八块。用归档隐藏特征和已保存更新后分类头复算每个训练步对八块探针的损失，先复核对角误差。

**判据**　误差超过1e-4停止。看五个有效批次在其余七块上的差值。跨块同向仅属方向线索，不将块视作独立训练。

**批注**　24个对角读数最大误差3.09e−7以内。5个有效更新换7个探针，各胜5、4、5、4、1次。均差−8.77e−6。不能把35格当35次训练。

[计划](../experiments/runs/20261229T161016Z-bb4a4c0f5dd6/plan.json) · [启动](../experiments/runs/20261229T161016Z-bb4a4c0f5dd6/start.json) · [输入](../experiments/runs/20261229T161016Z-bb4a4c0f5dd6/inputs.jsonl) · [原始流](../experiments/runs/20261229T161016Z-bb4a4c0f5dd6/streams/) · [过程事件](../experiments/runs/20261229T161016Z-bb4a4c0f5dd6/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T161016Z-bb4a4c0f5dd6/outputs/summary.json)

## L25　F46 竞争解释的最低成本判别（完成）

[20261229T161020Z-f775880e58f6](../experiments/runs/20261229T161020Z-f775880e58f6/) · 父记录 [20261228T201819Z-c535523b0ec1](../experiments/runs/20261228T201819Z-c535523b0ec1/) · [completed](../experiments/runs/20261229T161020Z-f775880e58f6/end.json) · [inconclusive](../experiments/runs/20261229T161020Z-f775880e58f6/notes/20261229T161131Z-a8fcda9c29b8.json)

**设计**　T128 初始两层解码。仅取已存同类几何一对一命中交集，比较三层框向末层的 L1 更新和向GT更新同向程度，同时查看汇总前后抵消。

**判据**　若IoU更高仍有反向更新则削弱必然一致；若相反少但求和强抵消则保留共享限制。非精确训练指派。

**批注**　309个双层同类命中且末层IoU更好的配对中，73个L1偏置方向相反。向量总和范数与个体范数之和比0.106。两机制可共存，非原生匹配。

[计划](../experiments/runs/20261229T161020Z-f775880e58f6/plan.json) · [启动](../experiments/runs/20261229T161020Z-f775880e58f6/start.json) · [输入](../experiments/runs/20261229T161020Z-f775880e58f6/inputs.jsonl) · [原始流](../experiments/runs/20261229T161020Z-f775880e58f6/streams/) · [过程事件](../experiments/runs/20261229T161020Z-f775880e58f6/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T161020Z-f775880e58f6/outputs/summary.json)

## L26　F02 F09 F17 竞争解释的最低成本判别（完成）

[20261229T161023Z-08f8a7eb74fe](../experiments/runs/20261229T161023Z-08f8a7eb74fe/) · 父记录 [20261228T201819Z-c535523b0ec1](../experiments/runs/20261228T201819Z-c535523b0ec1/) · [completed](../experiments/runs/20261229T161023Z-08f8a7eb74fe/end.json) · [inconclusive](../experiments/runs/20261229T161023Z-08f8a7eb74fe/notes/20261229T161132Z-532c3ea7dd22.json)

**设计**　T128 800/1333。按原有同类近邻定义分图比较前50掉出率，并比较等量隐藏后错位改配与近邻的关联。

**判据**　按图内同尺寸比较邻近与孤立，事件不足不作群体判断；只检验排序和模拟隐藏，不推断跨层回退。

**批注**　同图同尺寸中近邻代表跌出23/268，孤立14/143。可比隐藏仅3对3。样本和匹配方式不足以裁决归因。

[计划](../experiments/runs/20261229T161023Z-08f8a7eb74fe/plan.json) · [启动](../experiments/runs/20261229T161023Z-08f8a7eb74fe/start.json) · [输入](../experiments/runs/20261229T161023Z-08f8a7eb74fe/inputs.jsonl) · [原始流](../experiments/runs/20261229T161023Z-08f8a7eb74fe/streams/) · [过程事件](../experiments/runs/20261229T161023Z-08f8a7eb74fe/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T161023Z-08f8a7eb74fe/outputs/summary.json)

## L27　F41 Q09 竞争解释的最低成本判别（完成）

[20261229T161025Z-30da90ad0913](../experiments/runs/20261229T161025Z-30da90ad0913/) · 父记录 [20261228T201819Z-c535523b0ec1](../experiments/runs/20261228T201819Z-c535523b0ec1/) · [completed](../experiments/runs/20261229T161025Z-30da90ad0913/end.json) · [inconclusive](../experiments/runs/20261229T161025Z-30da90ad0913/notes/20261229T161133Z-5cff98bace09.json)

**设计**　T128 同状态。复算主路和复制五份目标的分类梯度，按主辅共同背景、互斥正负、其余槽逐类拆分。

**判据**　若冲突槽本身内积为负而汇总转正，支持聚合掩盖；另算共享偏置，不能代替原生共享解码器。

**批注**　125个存在冲突的图上冲突分类内积均负。合计−0.02477，共同背景+0.01567，共同正槽+0.08778。正槽贡献更大，不能全归背景；与原低分辨率全参数分开。

[计划](../experiments/runs/20261229T161025Z-30da90ad0913/plan.json) · [启动](../experiments/runs/20261229T161025Z-30da90ad0913/start.json) · [输入](../experiments/runs/20261229T161025Z-30da90ad0913/inputs.jsonl) · [原始流](../experiments/runs/20261229T161025Z-30da90ad0913/streams/) · [过程事件](../experiments/runs/20261229T161025Z-30da90ad0913/outputs/) · [控制台](validation-history/console/first.log) · [摘要](../experiments/runs/20261229T161025Z-30da90ad0913/outputs/summary.json)

## L28　Q23 F10 竞争解释的最低成本判别（完成）

[20261229T161356Z-9afab146fa27](../experiments/runs/20261229T161356Z-9afab146fa27/) · 父记录 [20261229T160928Z-075094abbe37](../experiments/runs/20261229T160928Z-075094abbe37/) · [completed](../experiments/runs/20261229T161356Z-9afab146fa27/end.json) · [inconclusive](../experiments/runs/20261229T161356Z-9afab146fa27/notes/20261229T161600Z-698d270b7630.json)

**设计**　D256 后128图。相同温度1.5，逐个标量变换及全向量softmax，固定类别和有效槽，复查跨图同类TP与FP严格逆序。

**判据**　若未经过滤已出现逆序，支持向量归一化可换序，不能替原论文AP归因。

**批注**　固定候选757676个跨图同类正负对。标量保序，全向量温度变换产生444个对转错、330个错转对，无类别改变。不能从逆序数直接判断AP变化。

[计划](../experiments/runs/20261229T161356Z-9afab146fa27/plan.json) · [启动](../experiments/runs/20261229T161356Z-9afab146fa27/start.json) · [输入](../experiments/runs/20261229T161356Z-9afab146fa27/inputs.jsonl) · [原始流](../experiments/runs/20261229T161356Z-9afab146fa27/streams/) · [过程事件](../experiments/runs/20261229T161356Z-9afab146fa27/outputs/) · [控制台](validation-history/console/further.log) · [摘要](../experiments/runs/20261229T161356Z-9afab146fa27/outputs/summary.json)

## L29　F06 F07 F08 竞争解释的最低成本判别（完成）

[20261229T161405Z-58328c7ec2a7](../experiments/runs/20261229T161405Z-58328c7ec2a7/) · 父记录 [20261229T161007Z-129dadcdfa22](../experiments/runs/20261229T161007Z-129dadcdfa22/) · [completed](../experiments/runs/20261229T161405Z-58328c7ec2a7/end.json) · [inconclusive](../experiments/runs/20261229T161405Z-58328c7ec2a7/notes/20261229T161600Z-54eb6409e40a.json)

**设计**　T640 同分辨率。另取其余512张冻结缓存，与T128分开报告，重复频率四分组约束置换、内区固定配对和对称放缩。

**判据**　排除前128后的恢复机会仍少于20图则不判群体。按图2000重抽方向需与第一批相同且区间不跨零。

**批注**　其余512图上官方粗类3219、细类3204、忽略类别3226，1000次置换无一达3219。内区2352配对左减右IoU均值差95%区间[0.00242,0.00860]，扩减缩跨零。与T128分开，P128已用于探索。

[计划](../experiments/runs/20261229T161405Z-58328c7ec2a7/plan.json) · [启动](../experiments/runs/20261229T161405Z-58328c7ec2a7/start.json) · [输入](../experiments/runs/20261229T161405Z-58328c7ec2a7/inputs.jsonl) · [原始流](../experiments/runs/20261229T161405Z-58328c7ec2a7/streams/) · [过程事件](../experiments/runs/20261229T161405Z-58328c7ec2a7/outputs/) · [控制台](validation-history/console/further.log) · [摘要](../experiments/runs/20261229T161405Z-58328c7ec2a7/outputs/summary.json)

## L30　F40 Q30 竞争解释的最低成本判别（完成）

[20261229T161412Z-0d9cac79a527](../experiments/runs/20261229T161412Z-0d9cac79a527/) · 父记录 [20261229T160950Z-21aad22fd6dd](../experiments/runs/20261229T160950Z-21aad22fd6dd/) · [completed](../experiments/runs/20261229T161412Z-0d9cac79a527/end.json) · [inconclusive](../experiments/runs/20261229T161412Z-0d9cac79a527/notes/20261229T161601Z-a316bbbb63c2.json)

**设计**　32个固定梯度状态。按原Focal梯度构造同状态加倍后裁剪，分开比较梯度被裁剪与未裁剪步，读回实际首步更新。

**判据**　裁后相对差小于0.001记为近似抵消。按裁剪是否触发分组，不能外推至分类定位共享训练。

**批注**　固定状态32步仅8步可由裁剪使加倍前后梯度近似相同，独立轨迹仅1步。首步两者均未裁剪，参数差4.43e−5。不能全归裁剪。

[计划](../experiments/runs/20261229T161412Z-0d9cac79a527/plan.json) · [启动](../experiments/runs/20261229T161412Z-0d9cac79a527/start.json) · [输入](../experiments/runs/20261229T161412Z-0d9cac79a527/inputs.jsonl) · [原始流](../experiments/runs/20261229T161412Z-0d9cac79a527/streams/) · [过程事件](../experiments/runs/20261229T161412Z-0d9cac79a527/outputs/) · [控制台](validation-history/console/further.log) · [摘要](../experiments/runs/20261229T161412Z-0d9cac79a527/outputs/summary.json)

## L31　F44 Q06 竞争解释的最低成本判别（完成）

[20261229T161414Z-c4b407c80dab](../experiments/runs/20261229T161414Z-c4b407c80dab/) · 父记录 [20261229T160955Z-338f819309fe](../experiments/runs/20261229T160955Z-338f819309fe/) · [completed](../experiments/runs/20261229T161414Z-c4b407c80dab/end.json) · [inconclusive](../experiments/runs/20261229T161414Z-c4b407c80dab/notes/20261229T161601Z-6784c459106d.json)

**设计**　P32 共同图。独立复现COCO bbox AP，对步5及32逐图配对删除。与原值误差超过0.001点停止。

**判据**　若终点删去某一图就翻转则削弱稳定交叉，反之削弱单图驱动。种子未知。

**批注**　共同P32四个AP基准均复核至1e−12内。删除任一图后第5步均落后，32步31次仍领先、1次反向。终点不稳，未复验多种子。

[计划](../experiments/runs/20261229T161414Z-c4b407c80dab/plan.json) · [启动](../experiments/runs/20261229T161414Z-c4b407c80dab/start.json) · [输入](../experiments/runs/20261229T161414Z-c4b407c80dab/inputs.jsonl) · [原始流](../experiments/runs/20261229T161414Z-c4b407c80dab/streams/) · [过程事件](../experiments/runs/20261229T161414Z-c4b407c80dab/outputs/) · [控制台](validation-history/console/further.log) · [摘要](../experiments/runs/20261229T161414Z-c4b407c80dab/outputs/summary.json)

## L32　F35 F43 竞争解释的最低成本判别（完成）

[20261229T161445Z-b9438978fee2](../experiments/runs/20261229T161445Z-b9438978fee2/) · 父记录 [20261229T161014Z-f2f41b41bc66](../experiments/runs/20261229T161014Z-f2f41b41bc66/) · [completed](../experiments/runs/20261229T161445Z-b9438978fee2/end.json) · [inconclusive](../experiments/runs/20261229T161445Z-b9438978fee2/notes/20261229T161601Z-9e7f43da410c.json)

**设计**　T128→P128 冻结800。固定初始匈牙利匹配与拒绝清单。保留全部匹配，96维共享偏置32步，作为共同参照。

**判据**　只测终点独立命中和AP，分组AP只在小目标输出。重复训练预算不用于确认。

**批注**　800探针基准128张起点AP65.9850，保留全部32步后65.8995、APS35.8843、765命中。归档初末预测、历史状态。与原320分辨率不合并。

[计划](../experiments/runs/20261229T161445Z-b9438978fee2/plan.json) · [启动](../experiments/runs/20261229T161445Z-b9438978fee2/start.json) · [输入](../experiments/runs/20261229T161445Z-b9438978fee2/inputs.jsonl) · [原始流](../experiments/runs/20261229T161445Z-b9438978fee2/streams/) · [过程事件](../experiments/runs/20261229T161445Z-b9438978fee2/outputs/) · [控制台](validation-history/console/heads.log) · [摘要](../experiments/runs/20261229T161445Z-b9438978fee2/outputs/summary.json)

## L33　F35 竞争解释的最低成本判别（完成）

[20261229T161449Z-b0f6a3d01cb3](../experiments/runs/20261229T161449Z-b0f6a3d01cb3/) · 父记录 [20261229T161014Z-f2f41b41bc66](../experiments/runs/20261229T161014Z-f2f41b41bc66/) · [completed](../experiments/runs/20261229T161449Z-b0f6a3d01cb3/end.json) · [inconclusive](../experiments/runs/20261229T161449Z-b0f6a3d01cb3/notes/20261229T161602Z-8ecd3844cf0d.json)

**设计**　T128→P128 冻结800。与L32同轨起点和顺序，IoU<0.3的正项只忽略，分类回归固定旧分母。

**判据**　若相对L32总体下降0.5或小目标下降1点，且大于L34增量，偏向正项缺失。

**批注**　固定原分母，忽略39项后65.7677、APS35.8104、765命中。相对基准差未达线。下一步区分改背景本身。

[计划](../experiments/runs/20261229T161449Z-b0f6a3d01cb3/plan.json) · [启动](../experiments/runs/20261229T161449Z-b0f6a3d01cb3/start.json) · [输入](../experiments/runs/20261229T161449Z-b0f6a3d01cb3/inputs.jsonl) · [原始流](../experiments/runs/20261229T161449Z-b0f6a3d01cb3/streams/) · [过程事件](../experiments/runs/20261229T161449Z-b0f6a3d01cb3/outputs/) · [控制台](validation-history/console/heads.log) · [摘要](../experiments/runs/20261229T161449Z-b0f6a3d01cb3/outputs/summary.json)

## L34　F35 竞争解释的最低成本判别（完成）

[20261229T161454Z-1be136624bc9](../experiments/runs/20261229T161454Z-1be136624bc9/) · 父记录 [20261229T161014Z-f2f41b41bc66](../experiments/runs/20261229T161014Z-f2f41b41bc66/) · [completed](../experiments/runs/20261229T161454Z-1be136624bc9/end.json) · [inconclusive](../experiments/runs/20261229T161454Z-1be136624bc9/notes/20261229T161602Z-dd5e5759bab3.json)

**设计**　T128→P128 冻结800。在L33基础上仅对被忽略槽加0.1背景项，分类回归固定旧分母。

**判据**　若相对L33总体下降0.5或小目标下降1点且大于去正项，则偏向主动背景。

**批注**　仅加背景，AP与APS仍为65.7677和35.8104。两项完全相同不证明计算等价，需复核状态更新与逐槽预测。

[计划](../experiments/runs/20261229T161454Z-1be136624bc9/plan.json) · [启动](../experiments/runs/20261229T161454Z-1be136624bc9/start.json) · [输入](../experiments/runs/20261229T161454Z-1be136624bc9/inputs.jsonl) · [原始流](../experiments/runs/20261229T161454Z-1be136624bc9/streams/) · [过程事件](../experiments/runs/20261229T161454Z-1be136624bc9/outputs/) · [控制台](validation-history/console/heads.log) · [摘要](../experiments/runs/20261229T161454Z-1be136624bc9/outputs/summary.json)

## L35　F35 竞争解释的最低成本判别（完成）

[20261229T161457Z-cc08e61b3322](../experiments/runs/20261229T161457Z-cc08e61b3322/) · 父记录 [20261229T161014Z-f2f41b41bc66](../experiments/runs/20261229T161014Z-f2f41b41bc66/) · [completed](../experiments/runs/20261229T161457Z-cc08e61b3322/end.json) · [inconclusive](../experiments/runs/20261229T161457Z-cc08e61b3322/notes/20261229T161603Z-3f7693b939cc.json)

**设计**　T128→P128 冻结800。在L34相同拒绝集合下仅恢复两项的动态分母。

**判据**　若相对L34总体变0.5或小目标变1点，支持分母有实用影响。未达线不判等效。

**批注**　恢复两项分母得到65.7351、APS35.8633、765命中。相对仅加背景变化远小于门槛。未判等效。

[计划](../experiments/runs/20261229T161457Z-cc08e61b3322/plan.json) · [启动](../experiments/runs/20261229T161457Z-cc08e61b3322/start.json) · [输入](../experiments/runs/20261229T161457Z-cc08e61b3322/inputs.jsonl) · [原始流](../experiments/runs/20261229T161457Z-cc08e61b3322/streams/) · [过程事件](../experiments/runs/20261229T161457Z-cc08e61b3322/outputs/) · [控制台](validation-history/console/heads.log) · [摘要](../experiments/runs/20261229T161457Z-cc08e61b3322/outputs/summary.json)

## L36　F35 F43 竞争解释的最低成本判别（完成）

[20261229T161501Z-6c5c69fb9be5](../experiments/runs/20261229T161501Z-6c5c69fb9be5/) · 父记录 [20261229T161014Z-f2f41b41bc66](../experiments/runs/20261229T161014Z-f2f41b41bc66/) · [completed](../experiments/runs/20261229T161501Z-6c5c69fb9be5/end.json) · [inconclusive](../experiments/runs/20261229T161501Z-6c5c69fb9be5/notes/20261229T161603Z-2d7c4f9d9348.json)

**设计**　T128→P128 冻结800。以同图同尺度等量随机忽略替代L33的拒绝名单，分类和回归分母固定。

**判据**　名单重叠另列，若L33与随机方向接近，仅削弱低IoU独有影响，不宣称等效。

**批注**　同图同尺度随机忽略39项，和原名单重叠17项。AP65.7722、APS35.9710、766命中。两组总体差不到0.005点；单种子非等效证明。

[计划](../experiments/runs/20261229T161501Z-6c5c69fb9be5/plan.json) · [启动](../experiments/runs/20261229T161501Z-6c5c69fb9be5/start.json) · [输入](../experiments/runs/20261229T161501Z-6c5c69fb9be5/inputs.jsonl) · [原始流](../experiments/runs/20261229T161501Z-6c5c69fb9be5/streams/) · [过程事件](../experiments/runs/20261229T161501Z-6c5c69fb9be5/outputs/) · [控制台](validation-history/console/heads.log) · [摘要](../experiments/runs/20261229T161501Z-6c5c69fb9be5/outputs/summary.json)

## L37　F35 事后诊断。L33 与 L34 相同 AP 是否因为代码路径等价？（首试失败，排除）

[20261229T161638Z-d8b14b07917b](../experiments/runs/20261229T161638Z-d8b14b07917b/) · 父记录 [20261229T161454Z-1be136624bc9](../experiments/runs/20261229T161454Z-1be136624bc9/) · [failed](../experiments/runs/20261229T161638Z-d8b14b07917b/end.json) · [invalid](../experiments/runs/20261229T161638Z-d8b14b07917b/notes/20261229T161652Z-5b82993e0340.json)

**设计**　T128→P128 冻结800。同一初始状态、批次和拒绝集合，逐步比较实际梯度、偏置状态、逐槽得分、类别、框和类内逆序。

**判据**　若梯度和状态不同，排除计算等价。若类别相同、无严格逆序、匹配阈值通过情况与对每个候选的真值IoU优先序均未改变，则同 AP 与离散评估相容。

**批注**　写入汇总前因 out 未定义退出。保留所有事件、异常栈和退出码。无可用端点，另立子运行仅修复输出目录变量。

[计划](../experiments/runs/20261229T161638Z-d8b14b07917b/plan.json) · [启动](../experiments/runs/20261229T161638Z-d8b14b07917b/start.json) · [输入](../experiments/runs/20261229T161638Z-d8b14b07917b/inputs.jsonl) · [原始流](../experiments/runs/20261229T161638Z-d8b14b07917b/streams/) · [过程事件](../experiments/runs/20261229T161638Z-d8b14b07917b/outputs/) · [控制台](validation-history/console/tie.log)

## L37　F35 事后诊断。L33 与 L34 相同 AP 是否因为代码路径等价？（重试完成）

[20261229T161656Z-9d3c9522b3f8](../experiments/runs/20261229T161656Z-9d3c9522b3f8/) · 父记录 [20261229T161638Z-d8b14b07917b](../experiments/runs/20261229T161638Z-d8b14b07917b/) · [completed](../experiments/runs/20261229T161656Z-9d3c9522b3f8/end.json) · [inconclusive](../experiments/runs/20261229T161656Z-9d3c9522b3f8/notes/20261229T161724Z-df6a15fa7a8d.json)

**设计**　T128→P128 冻结800。同一初始状态、批次和拒绝集合，逐步比较实际梯度、偏置状态、逐槽得分、类别、框和类内逆序。

**判据**　若梯度和状态不同，排除计算等价。若类别相同、无严格逆序、匹配阈值通过情况与对每个候选的真值IoU优先序均未改变，则同 AP 与离散评估相容。

**批注**　31/32 步梯度不同，末状态距离0.00323，12800个得分均不同，类别和同类IoU阈值通过情况未变。仍发现8个严格逆序对，不能写成全保序，另核对可命中性。

[计划](../experiments/runs/20261229T161656Z-9d3c9522b3f8/plan.json) · [启动](../experiments/runs/20261229T161656Z-9d3c9522b3f8/start.json) · [输入](../experiments/runs/20261229T161656Z-9d3c9522b3f8/inputs.jsonl) · [原始流](../experiments/runs/20261229T161656Z-9d3c9522b3f8/streams/) · [过程事件](../experiments/runs/20261229T161656Z-9d3c9522b3f8/outputs/) · [控制台](validation-history/console/retry.log) · [摘要](../experiments/runs/20261229T161656Z-9d3c9522b3f8/outputs/summary.json)

## L38　F35 事后拆分 L37 发现的八个逆序对（完成）

[20261229T161737Z-025c74643240](../experiments/runs/20261229T161737Z-025c74643240/) · 父记录 [20261229T161656Z-9d3c9522b3f8](../experiments/runs/20261229T161656Z-9d3c9522b3f8/) · [completed](../experiments/runs/20261229T161737Z-025c74643240/end.json) · [inconclusive](../experiments/runs/20261229T161737Z-025c74643240/notes/20261229T224748Z-ffa42eaf007b.json)

**设计**　T128→P128 冻结800。两个端点的共同槽按同类跨候选穷举，记录发生严格逆序的双方、所属图、分数及同类真值最大IoU。

**判据**　若两端均不能命中任一普通真值且类别次序相邻区未跨有效项，则换序未动TP次序。不能引申到其他检查点。

**批注**　八对逆序中六对均无非拥挤同类框达到0.5，另两对至少一端有机会。最大IoU不是经评估器分配的命中，后续重放同类贪心匹配及精度曲线。

[计划](../experiments/runs/20261229T161737Z-025c74643240/plan.json) · [启动](../experiments/runs/20261229T161737Z-025c74643240/start.json) · [输入](../experiments/runs/20261229T161737Z-025c74643240/inputs.jsonl) · [原始流](../experiments/runs/20261229T161737Z-025c74643240/streams/) · [过程事件](../experiments/runs/20261229T161737Z-025c74643240/outputs/) · [控制台](validation-history/console/pair.log) · [摘要](../experiments/runs/20261229T161737Z-025c74643240/outputs/summary.json)

## L39　F35 后验复核，L38 的两对潜在命中是否改变实际评估序列？（完成）

[20261229T224834Z-de7f1297c602](../experiments/runs/20261229T224834Z-de7f1297c602/) · 父记录 [20261229T161737Z-025c74643240](../experiments/runs/20261229T161737Z-025c74643240/) · [completed](../experiments/runs/20261229T224834Z-de7f1297c602/end.json) · [inconclusive](../experiments/runs/20261229T224834Z-de7f1297c602/notes/20261229T224853Z-2be32a066821.json)

**设计**　T128→P128 冻结800。固定原预测，给原评估器增加类别、槽号和阈值级跟踪。在每个阈值对照有效 TP/FP 序列和 101 点插值精度。

**判据**　重算 AP 与两臂原值差超过 1e-8 点或逆序对数不等于 8 则停止。有效序列全同支持排序变动在计分前消失；序列不同但精度相同支持插值抹平。精度有差时检查汇总抵消。

**批注**　对 L33/L34 重算 AP=65.76774042777984、小目标 AP=35.810361842662374。八对换序里有一对涉及真实 TP，但 740 个整体类别×阈值及 440 个小目标单元的有效 TP/FP 序列均不变，插值前已相同。这只能解释当前端点同分，不能宣称监督等效。

[计划](../experiments/runs/20261229T224834Z-de7f1297c602/plan.json) · [启动](../experiments/runs/20261229T224834Z-de7f1297c602/start.json) · [输入](../experiments/runs/20261229T224834Z-de7f1297c602/inputs.jsonl) · [原始流](../experiments/runs/20261229T224834Z-de7f1297c602/streams/) · [过程事件](../experiments/runs/20261229T224834Z-de7f1297c602/outputs/) · [控制台](validation-history/console/trace.log) · [摘要](../experiments/runs/20261229T224834Z-de7f1297c602/outputs/summary.json)

## L40　F01、F03，追回者原始名次与几何回退槽的去向（完成）

[20261229T225041Z-b63edd0a7d17](../experiments/runs/20261229T225041Z-b63edd0a7d17/) · 父记录 [20261228T194417Z-802e864d276b](../experiments/runs/20261228T194417Z-802e864d276b/) · [completed](../experiments/runs/20261229T225041Z-b63edd0a7d17/end.json) · [inconclusive](../experiments/runs/20261229T225041Z-b63edd0a7d17/notes/20261229T225103Z-9de58a608482.json)

**设计**　D256。追踪已配对代表的实际名次。按原 12 个 geometry 回退检查第3层对应槽在4至6层有无接管另一 GT 的全槽匹配。

**判据**　过半追回者确有原 51–100 匹配支持排名解释。未见换目标仅削弱直接接管的强说法，候选可能靠近邻居但未获配对。

**批注**　47个追回者中24个第三层已配在51–100名。12个几何回退槽在后3层从未被另一个目标以0.5门槛配走。只削弱明确接管，不排除向其他目标靠近或改配失败。

[计划](../experiments/runs/20261229T225041Z-b63edd0a7d17/plan.json) · [启动](../experiments/runs/20261229T225041Z-b63edd0a7d17/start.json) · [输入](../experiments/runs/20261229T225041Z-b63edd0a7d17/inputs.jsonl) · [原始流](../experiments/runs/20261229T225041Z-b63edd0a7d17/streams/) · [过程事件](../experiments/runs/20261229T225041Z-b63edd0a7d17/outputs/) · [控制台](validation-history/console/L40.log) · [摘要](../experiments/runs/20261229T225041Z-b63edd0a7d17/outputs/summary.json)

## L41　F20、F21，高分同类重叠能否解释 AP 方向（完成）

[20261229T225043Z-8065f85c8e7f](../experiments/runs/20261229T225043Z-8065f85c8e7f/) · 父记录 [20261228T201806Z-93b9474fb853](../experiments/runs/20261228T201806Z-93b9474fb853/) · [completed](../experiments/runs/20261229T225043Z-8065f85c8e7f/end.json) · [inconclusive](../experiments/runs/20261229T225043Z-8065f85c8e7f/notes/20261229T225104Z-5cc3582c7e0e.json)

**设计**　D64。按原配额重放 4 格末层输出，统计存在更高分同类、相互 IoU>0.7 的候选，按分数0.3/0.5/0.7及每图前10分开。

**判据**　若排名臂高分重叠没有增加，削弱高分重复数量主导。重叠不等于真值重复或错类，不能替代 AP 交互区间。

**批注**　压缩前后同类高重叠代理各有3200候选。按图配额使得分≥0.5的重叠数分别22→31、1→12，但AP方向相反。仅凭高分重叠数量不能解释差异。不能等同真值重复或前排FP。

[计划](../experiments/runs/20261229T225043Z-8065f85c8e7f/plan.json) · [启动](../experiments/runs/20261229T225043Z-8065f85c8e7f/start.json) · [输入](../experiments/runs/20261229T225043Z-8065f85c8e7f/inputs.jsonl) · [原始流](../experiments/runs/20261229T225043Z-8065f85c8e7f/streams/) · [过程事件](../experiments/runs/20261229T225043Z-8065f85c8e7f/outputs/) · [控制台](validation-history/console/L41.log) · [摘要](../experiments/runs/20261229T225043Z-8065f85c8e7f/outputs/summary.json)

## L42　F23、F24，随机损伤的重叠是否偏在低分（完成）

[20261229T225045Z-73ed5277ce9c](../experiments/runs/20261229T225045Z-73ed5277ce9c/) · 父记录 [20261228T202850Z-b937ce0a7a06](../experiments/runs/20261228T202850Z-b937ce0a7a06/) · [completed](../experiments/runs/20261229T225045Z-73ed5277ce9c/end.json) · [inconclusive](../experiments/runs/20261229T225045Z-73ed5277ce9c/notes/20261229T225104Z-321d9c793f8c.json)

**设计**　D32。同类重叠定义同 L41，固定原输出、单掩码、置零与同槽，按原图分层同时测未截断重叠量。

**判据**　若单掩码附加重叠主要发生在低于0.5的槽，支持低分机制的代理预测。单掩码不外推到其他头。

**批注**　损伤后同类高重叠总数1541→1759，得分≥0.5部分17→62。新增量多数出现在低分段，不能据此认为高分预测不受影响。仅一份掩码。

[计划](../experiments/runs/20261229T225045Z-73ed5277ce9c/plan.json) · [启动](../experiments/runs/20261229T225045Z-73ed5277ce9c/start.json) · [输入](../experiments/runs/20261229T225045Z-73ed5277ce9c/inputs.jsonl) · [原始流](../experiments/runs/20261229T225045Z-73ed5277ce9c/streams/) · [过程事件](../experiments/runs/20261229T225045Z-73ed5277ce9c/outputs/) · [控制台](validation-history/console/L42.log) · [摘要](../experiments/runs/20261229T225045Z-73ed5277ce9c/outputs/summary.json)

## L43　F15，开发阈值的重抽敏感性与图像构成（首试失败，排除）

[20261229T225047Z-515b56e8a408](../experiments/runs/20261229T225047Z-515b56e8a408/) · 父记录 [20261228T205111Z-f6f6ac5248ec](../experiments/runs/20261228T205111Z-f6f6ac5248ec/) · [failed](../experiments/runs/20261229T225047Z-515b56e8a408/end.json) · [invalid](../experiments/runs/20261229T225047Z-515b56e8a408/notes/20261229T225104Z-a57a850af785.json)

**设计**　P128 与前512图。固定第65高负槽门槛。以图为单位在 P128 重抽 2000 次，记录固定前512图上的误报变化。按真值数 0–3、4–9、10+ 以双向标准化分解每图误报差。

**判据**　若构成变化解释两种顺序下过半差距则支持同域构成线索，否则检查组内部分。前512训练图并非独立留出，不接触 V4000，不视作该漂移的复现。

**批注**　重抽索引本身是0–127，但和512相加前未转宽类型。NumPy拒绝相加而退出。保留已写分组事件，整次不参与判定，仅更改索引运算后重试。

[计划](../experiments/runs/20261229T225047Z-515b56e8a408/plan.json) · [启动](../experiments/runs/20261229T225047Z-515b56e8a408/start.json) · [输入](../experiments/runs/20261229T225047Z-515b56e8a408/inputs.jsonl) · [原始流](../experiments/runs/20261229T225047Z-515b56e8a408/streams/) · [过程事件](../experiments/runs/20261229T225047Z-515b56e8a408/outputs/) · [控制台](validation-history/console/L43.log)

## L43　F15，开发阈值的重抽敏感性与图像构成（重试完成）

[20261229T225105Z-8fd4e82c5e12](../experiments/runs/20261229T225105Z-8fd4e82c5e12/) · 父记录 [20261229T225047Z-515b56e8a408](../experiments/runs/20261229T225047Z-515b56e8a408/) · [completed](../experiments/runs/20261229T225105Z-8fd4e82c5e12/end.json) · [inconclusive](../experiments/runs/20261229T225105Z-8fd4e82c5e12/notes/20261229T225115Z-797cbe57413c.json)

**设计**　P128 与前512图。固定第65高负槽门槛。以图为单位在 P128 重抽 2000 次，记录固定前512图上的误报变化。按真值数 0–3、4–9、10+ 以双向标准化分解每图误报差。

**判据**　若构成变化解释两种顺序下过半差距则支持同域构成线索，否则检查组内部分。前512训练图并非独立留出，不接触 V4000，不视作该漂移的复现。

**批注**　仅开发域。P128原阈值0.93751085下误报0.5次/图，前512图为0.5332。目标数构成贡献0.0216至0.0273次/图。按图重抽阈值的95%分位范围0.9175至0.9543。前512图非独立留出，不判V4000。

[计划](../experiments/runs/20261229T225105Z-8fd4e82c5e12/plan.json) · [启动](../experiments/runs/20261229T225105Z-8fd4e82c5e12/start.json) · [输入](../experiments/runs/20261229T225105Z-8fd4e82c5e12/inputs.jsonl) · [原始流](../experiments/runs/20261229T225105Z-8fd4e82c5e12/streams/) · [过程事件](../experiments/runs/20261229T225105Z-8fd4e82c5e12/outputs/) · [控制台](validation-history/console/L43-retry.log) · [摘要](../experiments/runs/20261229T225105Z-8fd4e82c5e12/outputs/summary.json)
