# L、M、N、P 系列　逐次运行与证据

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

# M 与 N 追加检验

M 登记源码号来自原离线工作树，入口链接指公开到本分支的文件。N 登记号可沿当前分支回查。N03 和 N04 虽正常退出，区间无效，只采纳 R 版。

## M01　F09B

[20261229T232742Z-3b8a89faa096](../experiments/runs/20261229T232742Z-3b8a89faa096/) · [completed](../experiments/runs/20261229T232742Z-3b8a89faa096/end.json) · [计划](../experiments/runs/20261229T232742Z-3b8a89faa096/plan.json) · [输入](../experiments/runs/20261229T232742Z-3b8a89faa096/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T232742Z-3b8a89faa096/start.json) · [原始流](../experiments/runs/20261229T232742Z-3b8a89faa096/streams/) · [输出](../experiments/runs/20261229T232742Z-3b8a89faa096/outputs/) · [汇总](../experiments/runs/20261229T232742Z-3b8a89faa096/outputs/summary.json) · [批注](../experiments/runs/20261229T232742Z-3b8a89faa096/notes/20261229T232854Z-e7570ec64bef.json)

上级 `20261228T201819Z-c535523b0ec1`。登记源码 `936ef0e991f376d9232e3886ae3bbe3ba84188e8`，仓库入口 [resolve_fixed.py](../resolve_fixed.py)。

T640 800。逐个目标删除并重解，记录同类归一化距离≤1的邻居、旧槽接收者及按图重抽2000次的再利用率差。

**判据**　若只有近邻图才重用且差区间为正，支持强预测。孤立目标也重用则削弱排他版本。

**记录**　T640 逐目标删除。近邻再利用58/2580，孤立3/1807，图重抽率差区间+1.42至+2.78个百分点。61例中54例转给同类近邻。支持竞争富集，削弱仅拥挤时发生，另查D256原名单。

## M02　F17A F17B

[20261229T232750Z-c1030ef573ad](../experiments/runs/20261229T232750Z-c1030ef573ad/) · [completed](../experiments/runs/20261229T232750Z-c1030ef573ad/end.json) · [计划](../experiments/runs/20261229T232750Z-c1030ef573ad/plan.json) · [输入](../experiments/runs/20261229T232750Z-c1030ef573ad/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T232750Z-c1030ef573ad/start.json) · [原始流](../experiments/runs/20261229T232750Z-c1030ef573ad/streams/) · [输出](../experiments/runs/20261229T232750Z-c1030ef573ad/outputs/) · [汇总](../experiments/runs/20261229T232750Z-c1030ef573ad/outputs/summary.json) · [批注](../experiments/runs/20261229T232750Z-c1030ef573ad/notes/20261229T232854Z-058283125b61.json)

上级 `20261228T201819Z-c535523b0ec1`。登记源码 `1219b14318ca6225966d61ca9365e77d3e4d7c23`，仓库入口 [resolve_fixed.py](../resolve_fixed.py)。

T640 800。按 GT 数、类别、面积档精确配平，比较原全槽代表掉出前50率。总预算32000固定，按≥0.1候选数排序，前半75后半25，比较近邻双中。

**判据**　图重抽2000次后近邻掉出率差或配额净增双中区间全正支持相应预测，跨零不判，负向削弱。

**记录**　固定32000总量，近邻双中1379→1417，增42丢4。图重抽净差22至56。配平后三条件掉出率差区间−3.99至+2.33个百分点。支持配额的局部预测，低分独立效应未决。转核原D256。

## M03　F13B

[20261229T232754Z-cc52cd2324aa](../experiments/runs/20261229T232754Z-cc52cd2324aa/) · [completed](../experiments/runs/20261229T232754Z-cc52cd2324aa/end.json) · [计划](../experiments/runs/20261229T232754Z-cc52cd2324aa/plan.json) · [输入](../experiments/runs/20261229T232754Z-cc52cd2324aa/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T232754Z-cc52cd2324aa/start.json) · [原始流](../experiments/runs/20261229T232754Z-cc52cd2324aa/streams/) · [输出](../experiments/runs/20261229T232754Z-cc52cd2324aa/outputs/) · [汇总](../experiments/runs/20261229T232754Z-cc52cd2324aa/outputs/summary.json) · [批注](../experiments/runs/20261229T232754Z-cc52cd2324aa/notes/20261229T232855Z-6637bfe0de39.json)

上级 `20261228T201819Z-c535523b0ec1`。登记源码 `db95d2232d46a10405636e2c134edf27edd133b6`，仓库入口 [resolve_fixed.py](../resolve_fixed.py)。

T512 拟合 P128 评价。仅改变权重，分别均衡预测类别、预测尺寸、负项减半。相同求根器与斜率，测截距、原分布探针BCE差。

**判据**　若自然构成重权使截距跨0.3且BCE增益缩水过半，支持构成主导。两者均未达线削弱强版本。人工改负项只作阳性对照。

**记录**　偏置−2.406，均类−2.310，均尺寸−2.409，探针BCE降幅均约0.063。负项减半移至−1.741。真实构成重权未过预设线，削弱构成主导。不可替代换域复评。

## M04　F36A

[20261229T232756Z-40ca2a426249](../experiments/runs/20261229T232756Z-40ca2a426249/) · [completed](../experiments/runs/20261229T232756Z-40ca2a426249/end.json) · [计划](../experiments/runs/20261229T232756Z-40ca2a426249/plan.json) · [输入](../experiments/runs/20261229T232756Z-40ca2a426249/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T232756Z-40ca2a426249/start.json) · [原始流](../experiments/runs/20261229T232756Z-40ca2a426249/streams/) · [输出](../experiments/runs/20261229T232756Z-40ca2a426249/outputs/) · [汇总](../experiments/runs/20261229T232756Z-40ca2a426249/outputs/summary.json) · [批注](../experiments/runs/20261229T232756Z-40ca2a426249/notes/20261229T232855Z-4a2603f9cd20.json)

上级 `20261229T161014Z-f2f41b41bc66`。登记源码 `cc595efd08cf5e64079292ba33aa6587721edc7a`，仓库入口 [resolve_fixed.py](../resolve_fixed.py)。

T128 固定输出 L23。同批同状态，以目标数超过批均值图的回归合梯度作参照。比较两种分母与该方向余弦，重抽32批。

**判据**　向密集图偏转的批次过半且均差区间全正支持即时方向，负向削弱，不解释AP。

**记录**　同一冻结状态32批有31批转向高于批均数的图，平均余弦差区间0.272至0.562。支持即时方向。未分解完整网络或320的性能变化。

## M05　F37A

[20261229T232758Z-f47b416997e5](../experiments/runs/20261229T232758Z-f47b416997e5/) · [completed](../experiments/runs/20261229T232758Z-f47b416997e5/end.json) · [计划](../experiments/runs/20261229T232758Z-f47b416997e5/plan.json) · [输入](../experiments/runs/20261229T232758Z-f47b416997e5/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T232758Z-f47b416997e5/start.json) · [原始流](../experiments/runs/20261229T232758Z-f47b416997e5/streams/) · [输出](../experiments/runs/20261229T232758Z-f47b416997e5/outputs/) · [汇总](../experiments/runs/20261229T232758Z-f47b416997e5/outputs/summary.json) · [批注](../experiments/runs/20261229T232758Z-f47b416997e5/notes/20261229T232855Z-50c0651a5645.json)

上级 `20261228T205126Z-c00fdf74cd62`。登记源码 `f1e2a32bf2ae78abeae98b748017a5f232d6ad14`，仓库入口 [resolve_fixed.py](../resolve_fixed.py)。

T32 × P128。读取已保存的实际分类梯度，按独立探针标注和初始指派重算分类头梯度，比较两梯度余弦。

**判据**　5批全探针同向且每批超过4块支持局部方向。混合则不判，反向削弱。每块不算独立训练。

**记录**　全探针梯度余弦差5批三正两负，分块为6、6、7、2、2块为正。均值+0.0532不满足判据。原5批不足，后续需新近似平局样本。

## M06　F42A Q24A

[20261229T232800Z-a4f9e07132c7](../experiments/runs/20261229T232800Z-a4f9e07132c7/) · [completed](../experiments/runs/20261229T232800Z-a4f9e07132c7/end.json) · [计划](../experiments/runs/20261229T232800Z-a4f9e07132c7/plan.json) · [输入](../experiments/runs/20261229T232800Z-a4f9e07132c7/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T232800Z-a4f9e07132c7/start.json) · [原始流](../experiments/runs/20261229T232800Z-a4f9e07132c7/streams/) · [输出](../experiments/runs/20261229T232800Z-a4f9e07132c7/outputs/) · [汇总](../experiments/runs/20261229T232800Z-a4f9e07132c7/outputs/summary.json) · [批注](../experiments/runs/20261229T232800Z-a4f9e07132c7/notes/20261229T232856Z-0e02c7a025e9.json)

上级 `20261229T052448Z-cac3c7406742`。登记源码 `6f6305cede8e470624dd1add39c0cf400c4fcf4f`，仓库入口 [resolve_fixed.py](../resolve_fixed.py)。

P128 320。解除一对一，检查k1无合格框的GT在守恒k5能否得到框，数新增候选是否集中于原有覆盖。

**判据**　新增集中原有覆盖达九成支持冗余部分。无框变有框削弱完全无救回版本。

**记录**　P128 613对613。48个候选变多的目标有43个原已覆盖，略低于九成。216个原无框目标救回5个。完全无救回被削弱，冗余主导未达线。只统计终点，需逐个新分配核查。

## M07　F47A F47B Q10A

[20261229T232802Z-83e8302a912e](../experiments/runs/20261229T232802Z-83e8302a912e/) · [completed](../experiments/runs/20261229T232802Z-83e8302a912e/end.json) · [计划](../experiments/runs/20261229T232802Z-83e8302a912e/plan.json) · [输入](../experiments/runs/20261229T232802Z-83e8302a912e/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T232802Z-83e8302a912e/start.json) · [原始流](../experiments/runs/20261229T232802Z-83e8302a912e/streams/) · [输出](../experiments/runs/20261229T232802Z-83e8302a912e/outputs/) · [汇总](../experiments/runs/20261229T232802Z-83e8302a912e/outputs/summary.json) · [批注](../experiments/runs/20261229T232802Z-83e8302a912e/notes/20261229T232856Z-1b8083c9b4da.json)

上级 `20261229T032650Z-8954f76b3954`。登记源码 `ce49395e11146d5da69bd47371c706ced3874f19`，仓库入口 [resolve_fixed.py](../resolve_fixed.py)。

P128 320 与32步轨迹。四格逐图删除重算交互，在首批后读取同图颈部单开相对基线的两处对齐损失。

**判据**　编码器和颈部损失平均同降支持兼容性线索。删图反号削弱交互稳健性。无等范数臂不作因果结论。

**记录**　四格AP重放通过。删一图交互区间−0.002至+0.244，127/128为正。仅颈部监督使后124图两损失平均变化−0.000922、−0.000008。弱兼容性线索，缺等范数臂，不能裁决主因。

## M08　F46B Q27A

[20261229T232818Z-dc0883ddfea4](../experiments/runs/20261229T232818Z-dc0883ddfea4/) · [completed](../experiments/runs/20261229T232818Z-dc0883ddfea4/end.json) · [计划](../experiments/runs/20261229T232818Z-dc0883ddfea4/plan.json) · [输入](../experiments/runs/20261229T232818Z-dc0883ddfea4/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T232818Z-dc0883ddfea4/start.json) · [原始流](../experiments/runs/20261229T232818Z-dc0883ddfea4/streams/) · [输出](../experiments/runs/20261229T232818Z-dc0883ddfea4/outputs/) · [汇总](../experiments/runs/20261229T232818Z-dc0883ddfea4/outputs/summary.json) · [批注](../experiments/runs/20261229T232818Z-dc0883ddfea4/notes/20261229T232856Z-4a611f36f51f.json)

上级 `20261229T030820Z-886c86a6ac33`。登记源码 `49b0026bfa5b32c0b2ee19ac1c75fc0941d908fd`，仓库入口 [resolve_fixed.py](../resolve_fixed.py)。

T128 320 初始两层。同目标双中且末层IoU更优时，比较独立和共享的等范数0.003单次教师方向更新，对真实L1的影响。

**判据**　独立平均改善、共享改善不足其一半支持抵消线索。未使用真实训练教师清单，不能确认优选效果。

**记录**　309对的等长更新，独立移动平均L1降0.000433，共享降0.000197。支持共享抵消分量，未验证优选强于等量随机。需对真实教师名单再检。

## M09　F01A F02A F02B F03A F04A Q12B

[20261229T232835Z-19c96a3878cf](../experiments/runs/20261229T232835Z-19c96a3878cf/) · [completed](../experiments/runs/20261229T232835Z-19c96a3878cf/end.json) · [计划](../experiments/runs/20261229T232835Z-19c96a3878cf/plan.json) · [输入](../experiments/runs/20261229T232835Z-19c96a3878cf/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T232835Z-19c96a3878cf/start.json) · [原始流](../experiments/runs/20261229T232835Z-19c96a3878cf/streams/) · [输出](../experiments/runs/20261229T232835Z-19c96a3878cf/outputs/) · [汇总](../experiments/runs/20261229T232835Z-19c96a3878cf/outputs/summary.json) · [批注](../experiments/runs/20261229T232835Z-19c96a3878cf/notes/20261229T232857Z-e1193656d14a.json)

上级 `20261228T194419Z-9d13bcd6c50f`。登记源码 `bf583e860b1b5c82d6d1d6365d5c61cce573a8e9`，仓库入口 [resolve_join.py](../resolve_join.py)。

D256 仅原始标注 ID。按图片及标注 ID 连接公开框表。逐层按旧代码复核 .3/.5/.75 含同类和无类的槽号与目标映射。

**判据**　1861 个目标必须全相等，9216 个映射全等才能用。无 crowd 时禁止替代官方 AP。

**记录**　公开框表的文件和Git指纹匹配。D256非crowd标注1861个按原ID全部对应，六层共9216个已封存匹配映射零差异。仅用于非crowd检验，不替代原完整标注。外部来源与限制见计划。

## M10　F01A F03A F04A Q12B

[20261229T233019Z-d9f522d4184e](../experiments/runs/20261229T233019Z-d9f522d4184e/) · [completed](../experiments/runs/20261229T233019Z-d9f522d4184e/end.json) · [计划](../experiments/runs/20261229T233019Z-d9f522d4184e/plan.json) · [输入](../experiments/runs/20261229T233019Z-d9f522d4184e/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233019Z-d9f522d4184e/start.json) · [原始流](../experiments/runs/20261229T233019Z-d9f522d4184e/streams/) · [输出](../experiments/runs/20261229T233019Z-d9f522d4184e/outputs/) · [汇总](../experiments/runs/20261229T233019Z-d9f522d4184e/outputs/summary.json) · [批注](../experiments/runs/20261229T233019Z-d9f522d4184e/notes/20261229T233113Z-2c7b48e53488.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `41825dcc850830d0801f3e16a9f885e437f0342f`，仓库入口 [resolution_dev.py](../resolution_dev.py)。

D256 按原 GT 顺序，六层冻结输出。缺 crowd，不报告标准AP。。逐GT算六层所有槽的最大IoU与原槽IoU，不要求配对。区分追回、回退、双漏及换槽救回。

**判据**　过半追回跨过.5支持几何主导，低于半数削弱主导。双漏中全程无框过半支持缺框。原槽先过线丢失、另一槽仍达标才算先后。换槽仍命中是分母差的直接例子。

**记录**　47个追回中15个真跨几何门槛。双漏358中218六层都无框。31个原槽IoU跌破0.5，16个仍有前50替补。12个几何回退中11个首步下降，仅2个原槽掉线时仍有替补。后者只在11图，不能推出通常时序。

## M11　F02A F02B F09B

[20261229T233022Z-4e720eef5d44](../experiments/runs/20261229T233022Z-4e720eef5d44/) · [completed](../experiments/runs/20261229T233022Z-4e720eef5d44/end.json) · [计划](../experiments/runs/20261229T233022Z-4e720eef5d44/plan.json) · [输入](../experiments/runs/20261229T233022Z-4e720eef5d44/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233022Z-4e720eef5d44/start.json) · [原始流](../experiments/runs/20261229T233022Z-4e720eef5d44/streams/) · [输出](../experiments/runs/20261229T233022Z-4e720eef5d44/outputs/) · [汇总](../experiments/runs/20261229T233022Z-4e720eef5d44/outputs/summary.json) · [批注](../experiments/runs/20261229T233022Z-4e720eef5d44/notes/20261229T233113Z-262424b3fb46.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `9f078bf6488735ae6db31058f8f2fdb701976ca6`，仓库入口 [resolution_dev.py](../resolution_dev.py)。

D256 按原 GT 顺序，六层冻结输出。缺 crowd，不报告标准AP。。原第3层命中集按类别、近邻、GT数每5个一档、初始IoU每0.2一档配平。重放四份删除清单，记录真实接收者。

**判据**　小目标率差仍显著为正支持残余尺寸关联，缩小过半且小目标更密集支持近邻线索。删除重用若多为同类近邻支持竞争。分母不足不作总体判断。

**记录**　条件可比权重各198，非小/小回退0.75和6.57，差区间+0.57至+5.56个百分点。控制后仍有尺寸关联，不能证明同像素机制。旧删除名单28个槽获接收，23个转同类近邻，一例来自孤立组。另做像素干预。

## M12　F08A F08B

[20261229T233025Z-e4eae834f528](../experiments/runs/20261229T233025Z-e4eae834f528/) · [failed](../experiments/runs/20261229T233025Z-e4eae834f528/end.json) · [计划](../experiments/runs/20261229T233025Z-e4eae834f528/plan.json) · [输入](../experiments/runs/20261229T233025Z-e4eae834f528/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233025Z-e4eae834f528/start.json) · [原始流](../experiments/runs/20261229T233025Z-e4eae834f528/streams/) · [输出](../experiments/runs/20261229T233025Z-e4eae834f528/outputs/) · 排除 · [批注](../experiments/runs/20261229T233025Z-e4eae834f528/notes/20261229T233114Z-1ebdb1f626ff.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `7c766e61b6b21e68d21f16a51cee509eb3ad9c60`，仓库入口 [resolution_dev.py](../resolution_dev.py)。

D256 按原 GT 顺序，六层冻结输出。缺 crowd，不报告标准AP。。锁定原匹配、排除边界，复原1.05与0.95比例，跟踪IoU与十档通过变化。

**判据**　预测面积偏大过半、增减IoU差按图重抽两个区间均高于零才支持偏大。未达线不归因AP。

**记录**　第一图算面积时两维右下角错减四维框，退出无汇总。保留失败，另立M12R。

## M13　F16B

[20261229T233026Z-968cc62fa264](../experiments/runs/20261229T233026Z-968cc62fa264/) · [completed](../experiments/runs/20261229T233026Z-968cc62fa264/end.json) · [计划](../experiments/runs/20261229T233026Z-968cc62fa264/plan.json) · [输入](../experiments/runs/20261229T233026Z-968cc62fa264/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233026Z-968cc62fa264/start.json) · [原始流](../experiments/runs/20261229T233026Z-968cc62fa264/streams/) · [输出](../experiments/runs/20261229T233026Z-968cc62fa264/outputs/) · [汇总](../experiments/runs/20261229T233026Z-968cc62fa264/outputs/summary.json) · [批注](../experiments/runs/20261229T233026Z-968cc62fa264/notes/20261229T233115Z-1e825fccf6c9.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `ae738ff0cc60c8ff7966127db8d2a2e148f65252`，仓库入口 [resolution_dev.py](../resolution_dev.py)。

D256 按原 GT 顺序，六层冻结输出。缺 crowd，不报告标准AP。。固定原NMS名单，以未抑制时0.5贪心身份拆分只去误报、只去正例与全去。重新匹配，计算普通目标APnc和逐档分数。

**判据**　两种单删AP50nc作用相反且各绝对至少0.2点、合删小于较小者才支持显著抵消。否则削弱大幅抵消。

**记录**　普通GT口径下删去10个TP、10113个其他候选。仅删其他项AP50nc升0.622，仅删TP降0.162，合删升0.506。存在部分相抵，未达双向0.2点及净变化条件，削弱大幅抵消。缺crowd，不推官方AP。

## M14　F17A F17B

[20261229T233037Z-cfd94edf97c5](../experiments/runs/20261229T233037Z-cfd94edf97c5/) · [completed](../experiments/runs/20261229T233037Z-cfd94edf97c5/end.json) · [计划](../experiments/runs/20261229T233037Z-cfd94edf97c5/plan.json) · [输入](../experiments/runs/20261229T233037Z-cfd94edf97c5/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233037Z-cfd94edf97c5/start.json) · [原始流](../experiments/runs/20261229T233037Z-cfd94edf97c5/streams/) · [输出](../experiments/runs/20261229T233037Z-cfd94edf97c5/outputs/) · [汇总](../experiments/runs/20261229T233037Z-cfd94edf97c5/outputs/summary.json) · [批注](../experiments/runs/20261229T233037Z-cfd94edf97c5/notes/20261229T233115Z-107ac8b1669e.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `1f88defe839bb3c3ce3894edffa3430040f8793b`，仓库入口 [resolution_dev.py](../resolution_dev.py)。

D256 按原 GT 顺序，六层冻结输出。缺 crowd，不报告标准AP。。保持12800总槽。按≥0.1候选数前半75、其余25，对比原50名近邻双中。固定图内GT数量、真类及尺度档比较全槽代表掉出率。

**判据**　原始575对及各图受损数先复核。配额净救回或近邻额外风险按图重抽区间全正支持相应解释，跨零未决。

**记录**　原575对近邻，固定50同时覆盖538对。同额重分新增26丢1，净+25，图重抽12至40。配平后近邻额外掉出率差区间−10.88至+2.09个百分点。支持配额效应，未区分得分偏低。分配规则固定。

## M12R　F08A F08B

[20261229T233049Z-1175602d187d](../experiments/runs/20261229T233049Z-1175602d187d/) · [failed](../experiments/runs/20261229T233049Z-1175602d187d/end.json) · [计划](../experiments/runs/20261229T233049Z-1175602d187d/plan.json) · [输入](../experiments/runs/20261229T233049Z-1175602d187d/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233049Z-1175602d187d/start.json) · [原始流](../experiments/runs/20261229T233049Z-1175602d187d/streams/) · [输出](../experiments/runs/20261229T233049Z-1175602d187d/outputs/) · 排除 · [批注](../experiments/runs/20261229T233049Z-1175602d187d/notes/20261229T233114Z-212ad6e030bb.json)

上级 `20261229T233025Z-e4eae834f528`。登记源码 `457d43817704f8d5b49126478546906bcb35f597`，仓库入口 [resolve_scale_retry.py](../resolve_scale_retry.py)。

D256 按原 GT 顺序，六层冻结输出。缺 crowd，不报告标准AP。。锁定原匹配、排除边界，复原1.05与0.95比例，跟踪IoU与十档通过变化。

**判据**　预测面积偏大过半、增减IoU差按图重抽两个区间均高于零才支持偏大。未达线不归因AP。

**记录**　更改面积切片时误改IoU输入，第一图退出，无汇总。保留失败和代码，以M12S修正。

## M12S　F08A F08B

[20261229T233057Z-9fda12d7ebf5](../experiments/runs/20261229T233057Z-9fda12d7ebf5/) · [completed](../experiments/runs/20261229T233057Z-9fda12d7ebf5/end.json) · [计划](../experiments/runs/20261229T233057Z-9fda12d7ebf5/plan.json) · [输入](../experiments/runs/20261229T233057Z-9fda12d7ebf5/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233057Z-9fda12d7ebf5/start.json) · [原始流](../experiments/runs/20261229T233057Z-9fda12d7ebf5/streams/) · [输出](../experiments/runs/20261229T233057Z-9fda12d7ebf5/outputs/) · [汇总](../experiments/runs/20261229T233057Z-9fda12d7ebf5/outputs/summary.json) · [批注](../experiments/runs/20261229T233057Z-9fda12d7ebf5/notes/20261229T233114Z-946a41d86423.json)

上级 `20261229T233049Z-1175602d187d`。登记源码 `cfca0a0758cf431e3c502cb27500f2ef6ef902be`，仓库入口 [resolve_scale_final.py](../resolve_scale_final.py)。

D256 按原 GT 顺序，六层冻结输出。缺 crowd，不报告标准AP。。锁定原匹配、排除边界，复原1.05与0.95比例，跟踪IoU与十档通过变化。

**判据**　预测面积偏大过半、增减IoU差按图重抽两个区间均高于零才支持偏大。未达线不归因AP。

**记录**　1157个内区配对，扩减缩的平均IoU差区间+0.00346至+0.01130，面积偏大比例区间0.487至0.549，未同时过线。差异未随去裁边消失，不能代替AP。与前两次失败分开。

## M15　F18A F18B Q15B

[20261229T233215Z-89637260c25b](../experiments/runs/20261229T233215Z-89637260c25b/) · [completed](../experiments/runs/20261229T233215Z-89637260c25b/end.json) · [计划](../experiments/runs/20261229T233215Z-89637260c25b/plan.json) · [输入](../experiments/runs/20261229T233215Z-89637260c25b/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233215Z-89637260c25b/start.json) · [原始流](../experiments/runs/20261229T233215Z-89637260c25b/streams/) · [输出](../experiments/runs/20261229T233215Z-89637260c25b/outputs/) · [汇总](../experiments/runs/20261229T233215Z-89637260c25b/outputs/summary.json) · [批注](../experiments/runs/20261229T233215Z-89637260c25b/notes/20261229T233318Z-9c4887cc6458.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `6c7b7270a9de32edfab4936e86131cb30ced6607`，仓库入口 [resolve_queries.py](../resolve_queries.py)。

D64 原图。普通目标，APnc仅作无crowd敏感性分析。。固定各自50槽名单，重配第三层同类及无类覆盖。末层共同槽独立重配。

**判据**　第三层两种覆盖都未净增支持补入不足。第三层净增且共同槽损失才支持后续抵消。

**记录**　第3层重配，同类333→336，无类348→350。末层同类342→341，共同保留槽338→336。支持初期有增量而共同槽后退，削弱初期无潜力。样本少，未隔离注意力因果。

## M16　F19A Q15A

[20261229T233217Z-6d22b6cb7856](../experiments/runs/20261229T233217Z-6d22b6cb7856/) · [completed](../experiments/runs/20261229T233217Z-6d22b6cb7856/end.json) · [计划](../experiments/runs/20261229T233217Z-6d22b6cb7856/plan.json) · [输入](../experiments/runs/20261229T233217Z-6d22b6cb7856/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233217Z-6d22b6cb7856/start.json) · [原始流](../experiments/runs/20261229T233217Z-6d22b6cb7856/streams/) · [输出](../experiments/runs/20261229T233217Z-6d22b6cb7856/outputs/) · [汇总](../experiments/runs/20261229T233217Z-6d22b6cb7856/outputs/summary.json) · [批注](../experiments/runs/20261229T233217Z-6d22b6cb7856/notes/20261229T233319Z-a5812adbee35.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `708c4769161aeb44e4c5be2ce4da661051cac731`，仓库入口 [resolve_queries.py](../resolve_queries.py)。

D64 原图。普通目标，APnc仅作无crowd敏感性分析。。按第三层相同K内被同类0.7 NMS删除数分上下各32图，计算末层规则差。

**判据**　K25净收益集中高冗余组且超过低组仅支持样本内预测。高低反向则削弱。事件少不外推。

**记录**　高低冗余组在K25各增2及3，分界均为10，有并列。没有高冗余集中，远不足20图，待更多不同冗余的图。

## M17　F20A F20B F21A F21B

[20261229T233219Z-b11edfc0972d](../experiments/runs/20261229T233219Z-b11edfc0972d/) · [completed](../experiments/runs/20261229T233219Z-b11edfc0972d/end.json) · [计划](../experiments/runs/20261229T233219Z-b11edfc0972d/plan.json) · [输入](../experiments/runs/20261229T233219Z-b11edfc0972d/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233219Z-b11edfc0972d/start.json) · [原始流](../experiments/runs/20261229T233219Z-b11edfc0972d/streams/) · [输出](../experiments/runs/20261229T233219Z-b11edfc0972d/outputs/) · [汇总](../experiments/runs/20261229T233219Z-b11edfc0972d/outputs/summary.json) · [批注](../experiments/runs/20261229T233219Z-b11edfc0972d/notes/20261229T233319Z-f02f36628120.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `0710e52958720708007ccd954fc164c10c970d6e`，仓库入口 [resolve_queries.py](../resolve_queries.py)。

D64 原图。普通目标，APnc仅作无crowd敏感性分析。。四格重算普通目标APnc，记录新增IoU、强误报与重复数。1000次同图权重重抽，保留完整序列。

**判据**　先核对覆盖四格。强误报增且AP50nc下降支持宽松损伤。新增过半低于0.6且AP75nc跌幅更大支持严格损伤。分组查同类覆盖差及APnc交互，跨零不归因。

**记录**　342/350/341/352全复核。按分数分配后强误报310→361，AP50nc降0.126，AP75nc降1.114。新增12个仅5个低于0.6。无crowd交互+1.855，1000次重抽区间0.003至3.592，临近零需扩大重抽及分解类别，不能替代官方AP。

## M18　F24A F24B Q17A Q17B

[20261229T233224Z-59cafae6e55b](../experiments/runs/20261229T233224Z-59cafae6e55b/) · [completed](../experiments/runs/20261229T233224Z-59cafae6e55b/end.json) · [计划](../experiments/runs/20261229T233224Z-59cafae6e55b/plan.json) · [输入](../experiments/runs/20261229T233224Z-59cafae6e55b/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233224Z-59cafae6e55b/start.json) · [原始流](../experiments/runs/20261229T233224Z-59cafae6e55b/streams/) · [输出](../experiments/runs/20261229T233224Z-59cafae6e55b/outputs/) · [汇总](../experiments/runs/20261229T233224Z-59cafae6e55b/outputs/summary.json) · [批注](../experiments/runs/20261229T233224Z-59cafae6e55b/notes/20261229T233319Z-de6062cacce1.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `60625efd131441e4b5786e5fcb48fd51acb7ec6a`，仓库入口 [resolve_queries.py](../resolve_queries.py)。

D32 自注意力干预。仅换已保存的损伤、自槽、置零名单。逐目标审计强命中、真重复和无近邻命中，比较NMS前后APnc。

**判据**　重复净增过半在低分且强TP保留至少95%支持单次预测。NMS使负差缩半支持去重，否则查孤立损失。不外推掩码。

**记录**　原889重复增至1103，其中高分18→49。原166个高分命中全部保住。支持单掩码的低分增量。只看本槽的APnc落差在NMS后仍约7.10，孤立命中77→71。削弱单纯去重，未估计跨掩码。

## M19　F25A F25B Q18A Q18B

[20261229T233228Z-7358c3f9be50](../experiments/runs/20261229T233228Z-7358c3f9be50/) · [completed](../experiments/runs/20261229T233228Z-7358c3f9be50/end.json) · [计划](../experiments/runs/20261229T233228Z-7358c3f9be50/plan.json) · [输入](../experiments/runs/20261229T233228Z-7358c3f9be50/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233228Z-7358c3f9be50/start.json) · [原始流](../experiments/runs/20261229T233228Z-7358c3f9be50/streams/) · [输出](../experiments/runs/20261229T233228Z-7358c3f9be50/outputs/) · [汇总](../experiments/runs/20261229T233228Z-7358c3f9be50/outputs/summary.json) · [批注](../experiments/runs/20261229T233228Z-7358c3f9be50/notes/20261229T233320Z-4a5973cdf386.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `ffef0bfb216ed5d88a3eb8d7b24f9fe95e7191ff`，仓库入口 [resolve_queries.py](../resolve_queries.py)。

D32 编码器干预。重建末网格，逐目标看是否有网格中心、是否选中、能否命中，分开小目标。

**判据**　先核对原覆盖。真值组小目标普遍缺名额支持局部名额线索。缺网格本身和选择错误分开。响应在同预算命中及AP均胜随机才支持局部排序预测。

**记录**　97个小目标中24个无中心。73个有机会者，真值优先覆盖68，响应覆盖72，命中8和13。支持局部响应排序，削弱普遍被大框挤占，仍需同覆盖的上下文对照。

## M20　F26B F27A F27B F29A F29B Q14A Q32A

[20261229T233230Z-550f088ede92](../experiments/runs/20261229T233230Z-550f088ede92/) · [failed](../experiments/runs/20261229T233230Z-550f088ede92/end.json) · [计划](../experiments/runs/20261229T233230Z-550f088ede92/plan.json) · [输入](../experiments/runs/20261229T233230Z-550f088ede92/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233230Z-550f088ede92/start.json) · [原始流](../experiments/runs/20261229T233230Z-550f088ede92/streams/) · [输出](../experiments/runs/20261229T233230Z-550f088ede92/outputs/) · 排除 · [批注](../experiments/runs/20261229T233230Z-550f088ede92/notes/20261229T233320Z-81f848c3c664.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `bdbc48bce8a286506a7f2bb2fc2e8dc880aeacb6`，仓库入口 [resolve_queries.py](../resolve_queries.py)。

D64 原图。普通目标，APnc仅作无crowd敏感性分析。。重放五组窗。分别统计合并前、NMS后、前100的0.5和0.75命中以及相对于原整图的大目标漏项。

**判据**　逐图复核原名单。大目标严格损失分解后，先缺失多支持候选不足，后丢多支持后处理。密度比轮换更多弱新增或高分重复才支持对应解释。

**记录**　第10图的无坐标偏移重算名单与原 lower 的 NMS 名单不符，未取得端点。保存断言和部分过程，另登记M20R复查。

## M21　F30A F30B

[20261229T233231Z-65264de7c423](../experiments/runs/20261229T233231Z-65264de7c423/) · [completed](../experiments/runs/20261229T233231Z-65264de7c423/end.json) · [计划](../experiments/runs/20261229T233231Z-65264de7c423/plan.json) · [输入](../experiments/runs/20261229T233231Z-65264de7c423/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233231Z-65264de7c423/start.json) · [原始流](../experiments/runs/20261229T233231Z-65264de7c423/streams/) · [输出](../experiments/runs/20261229T233231Z-65264de7c423/outputs/) · [汇总](../experiments/runs/20261229T233231Z-65264de7c423/outputs/summary.json) · [批注](../experiments/runs/20261229T233231Z-65264de7c423/notes/20261229T233321Z-04d816abbd20.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `269c57994edc32e0aa056735f1a41de6efce8a82`，仓库入口 [resolve_queries.py](../resolve_queries.py)。

D64 原图。普通目标，APnc仅作无crowd敏感性分析。。按原图和所选窗重算步长32的token数，核对像素，分调用顺序查看耗时比与序列长度平方和比的秩相关。

**判据**　两顺序相关均大于0.3支持变化趋势。两者均非正则削弱简单比例，不能替代算子计时。

**记录**　64对平方和比中位0.535，耗时比中位0.911，分顺序秩相关−0.016、0.058。形状区间很窄，不符合两顺序均正相关大于0.3。缺逐算子用时，两说未决。

## M20R　F26B F27A F27B F29A F29B Q14A Q32A

[20261229T233254Z-062f71b1605b](../experiments/runs/20261229T233254Z-062f71b1605b/) · [completed](../experiments/runs/20261229T233254Z-062f71b1605b/end.json) · [计划](../experiments/runs/20261229T233254Z-062f71b1605b/plan.json) · [输入](../experiments/runs/20261229T233254Z-062f71b1605b/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233254Z-062f71b1605b/start.json) · [原始流](../experiments/runs/20261229T233254Z-062f71b1605b/streams/) · [输出](../experiments/runs/20261229T233254Z-062f71b1605b/outputs/) · [汇总](../experiments/runs/20261229T233254Z-062f71b1605b/outputs/summary.json) · [批注](../experiments/runs/20261229T233254Z-062f71b1605b/notes/20261229T233321Z-0548519c2f1e.json)

上级 `20261229T233230Z-550f088ede92`。登记源码 `67f38c3b1298894ebd2c49cf2446940b57aa2647`，仓库入口 [resolve_merge.py](../resolve_merge.py)。

D64 原图。普通目标，APnc仅作无crowd敏感性分析。。重放五组窗。分别统计合并前、NMS后、前100的0.5和0.75命中以及相对于原整图的大目标漏项。

**判据**　逐图复核原名单。大目标严格损失分解后，先缺失多支持候选不足，后丢多支持后处理。密度比轮换更多弱新增或高分重复才支持对应解释。

**记录**　重现原坐标偏移后5组320份名单全等。相对强整图四窗在0.75下原先无框丢3个大目标，后处理再丢7个，其中NMS 3、截断4。密度对轮换弱新增13对4，强重复90对69。需再分离密度窗抑制来源。

## M22　F02A F02B

[20261229T233435Z-33df540d0176](../experiments/runs/20261229T233435Z-33df540d0176/) · [completed](../experiments/runs/20261229T233435Z-33df540d0176/end.json) · [计划](../experiments/runs/20261229T233435Z-33df540d0176/plan.json) · [输入](../experiments/runs/20261229T233435Z-33df540d0176/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233435Z-33df540d0176/start.json) · [原始流](../experiments/runs/20261229T233435Z-33df540d0176/streams/) · [输出](../experiments/runs/20261229T233435Z-33df540d0176/outputs/) · [汇总](../experiments/runs/20261229T233435Z-33df540d0176/outputs/summary.json) · [批注](../experiments/runs/20261229T233435Z-33df540d0176/notes/20261229T233527Z-926655584338.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `e87ab1377de17046be461a38b6d844773f7efea2`，仓库入口 [resolve_detail.py](../resolve_detail.py)。

D256原前50命中。按输入像素上下左右各挪2像素，保持原槽和类别。按M11共同区间条件重权，比较额外IoU跌幅及掉线。

**判据**　两项差区间均全正支持像素敏感性。不能据此说明原网络移动来源。

**记录**　控制同类、目标数档、初始IoU档、同类近邻后，四向2像素干预小目标多降IoU 0.0126至0.0199，过线损失率差区间+0.40至+2.77个百分点。支持尺寸敏感。实际掉线稀少，非原始回退的因果比例。

## M23　F21A F21B

[20261229T233438Z-290c766a1e0e](../experiments/runs/20261229T233438Z-290c766a1e0e/) · [completed](../experiments/runs/20261229T233438Z-290c766a1e0e/end.json) · [计划](../experiments/runs/20261229T233438Z-290c766a1e0e/plan.json) · [输入](../experiments/runs/20261229T233438Z-290c766a1e0e/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233438Z-290c766a1e0e/start.json) · [原始流](../experiments/runs/20261229T233438Z-290c766a1e0e/streams/) · [输出](../experiments/runs/20261229T233438Z-290c766a1e0e/outputs/) · [汇总](../experiments/runs/20261229T233438Z-290c766a1e0e/outputs/summary.json) · [批注](../experiments/runs/20261229T233438Z-290c766a1e0e/notes/20261229T233528Z-73d0549723a2.json)

上级 `20261229T233219Z-b11edfc0972d`。登记源码 `001a6b01bbc9f4127eab6b29bb5866b333428d5e`，仓库入口 [resolve_detail.py](../resolve_detail.py)。

D64 原GT，不计 crowd。APnc 仅作敏感性分析。。M17下限邻近零，独立种子137追加5000次配对重抽，按类和逐图删除复查交互。

**判据**　这是看到结果后追加的敏感性分析。若区间跨零保持未决，删三类后翻转支持少数类驱动。不择优报告。

**记录**　另5000次图重抽交互区间−0.015至3.640，131次非正。去掉贡献最大的三类后−0.0054。单图删除仍全正。事后筛类仅测敏感性，不能解释为证实无效，保留两次重抽。

## M24　F26B

[20261229T233447Z-14a42bae53f4](../experiments/runs/20261229T233447Z-14a42bae53f4/) · [completed](../experiments/runs/20261229T233447Z-14a42bae53f4/end.json) · [计划](../experiments/runs/20261229T233447Z-14a42bae53f4/plan.json) · [输入](../experiments/runs/20261229T233447Z-14a42bae53f4/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233447Z-14a42bae53f4/start.json) · [原始流](../experiments/runs/20261229T233447Z-14a42bae53f4/streams/) · [输出](../experiments/runs/20261229T233447Z-14a42bae53f4/outputs/) · [汇总](../experiments/runs/20261229T233447Z-14a42bae53f4/outputs/summary.json) · [批注](../experiments/runs/20261229T233447Z-14a42bae53f4/notes/20261229T233528Z-6ce46e65e028.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `3c555c257f1256aba80e6796368a439b9c5b24fa`，仓库入口 [resolve_detail.py](../resolve_detail.py)。

D64 原GT，不计 crowd。APnc 仅作敏感性分析。。密度窗相对原低分辨率整图NMS终点，在0.75下逐个检查大目标、跨边界及是否有更高分窗口框压制原代表。

**判据**　出现未截断且被高分窗框压制的真实损失支持局部机制。无此案例削弱该具体预测。

**记录**　从低分辨率整图NMS终点到密度窗丢失的两个严格大目标均部分截断，均有更高分窗框压制。没有未截断实例。仅2个案例，不能判总体贡献。

## M25　F48A F48B Q31B

[20261229T233449Z-ecd753875fd7](../experiments/runs/20261229T233449Z-ecd753875fd7/) · [completed](../experiments/runs/20261229T233449Z-ecd753875fd7/end.json) · [计划](../experiments/runs/20261229T233449Z-ecd753875fd7/plan.json) · [输入](../experiments/runs/20261229T233449Z-ecd753875fd7/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233449Z-ecd753875fd7/start.json) · [原始流](../experiments/runs/20261229T233449Z-ecd753875fd7/streams/) · [输出](../experiments/runs/20261229T233449Z-ecd753875fd7/outputs/) · [汇总](../experiments/runs/20261229T233449Z-ecd753875fd7/outputs/summary.json) · [批注](../experiments/runs/20261229T233449Z-ecd753875fd7/notes/20261229T233528Z-71c3b0e3fd03.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `0073c20a41be16ad0f494f3cf43cbe05bd800179`，仓库入口 [resolve_detail.py](../resolve_detail.py)。

D64 原GT，不计 crowd。APnc 仅作敏感性分析。。核对原两模型低代价配对。统计同类且均不达标数。用预测面积和GT数量两档四组分别重拟合EM，每图每类等名额重排。

**判据**　原名单须完全复原。共同错误超过同类保留一半支持可靠性风险。分层追回与分数规则缺口过半支持拟合解释。仅作特权诊断。

**记录**　3806个保留配对里2280个同类，其中1435个双方均无合格同类目标。高分同类中55/295。按尺度和密度分组再拟合仍374，置信排序同额382。支持共同错误，削弱本分组能修复的预测。

## M26　F49A

[20261229T233451Z-d615a44e7274](../experiments/runs/20261229T233451Z-d615a44e7274/) · [completed](../experiments/runs/20261229T233451Z-d615a44e7274/end.json) · [计划](../experiments/runs/20261229T233451Z-d615a44e7274/plan.json) · [输入](../experiments/runs/20261229T233451Z-d615a44e7274/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233451Z-d615a44e7274/start.json) · [原始流](../experiments/runs/20261229T233451Z-d615a44e7274/streams/) · [输出](../experiments/runs/20261229T233451Z-d615a44e7274/outputs/) · [汇总](../experiments/runs/20261229T233451Z-d615a44e7274/outputs/summary.json) · [批注](../experiments/runs/20261229T233451Z-d615a44e7274/notes/20261229T233529Z-c2e51e36b07f.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `fe3d721c39ffc8f08e1cbaefb7163d5bc6e518ac`，仓库入口 [resolve_detail.py](../resolve_detail.py)。

D64 原GT，不计 crowd。APnc 仅作敏感性分析。。以T640中类别频次不高于D256出现类的频次中位作低频代理，追踪有效淘汰项的类内名次。

**判据**　先验证397和389。过半来自低频且比原命中低频占比高支持长尾线索，反向削弱长尾主导。不是完整训练频次。

**记录**　D64真实丢8得0，4个低频，2个类内第1名仍被全局淘汰。支持确有挤出，不足以判长尾主导。T640仅为频率代理。

## M27　Q04A Q04B

[20261229T233453Z-803099eeb378](../experiments/runs/20261229T233453Z-803099eeb378/) · [completed](../experiments/runs/20261229T233453Z-803099eeb378/end.json) · [计划](../experiments/runs/20261229T233453Z-803099eeb378/plan.json) · [输入](../experiments/runs/20261229T233453Z-803099eeb378/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233453Z-803099eeb378/start.json) · [原始流](../experiments/runs/20261229T233453Z-803099eeb378/streams/) · [输出](../experiments/runs/20261229T233453Z-803099eeb378/outputs/) · [汇总](../experiments/runs/20261229T233453Z-803099eeb378/outputs/summary.json) · [批注](../experiments/runs/20261229T233453Z-803099eeb378/notes/20261229T233529Z-3b21da4f74d9.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `bd0ec3f59eb53ee4c5fa9652a4ed53e66da8be56`，仓库入口 [resolve_detail.py](../resolve_detail.py)。

D64 原GT，不计 crowd。APnc 仅作敏感性分析。。相同图、相同前100、同类NMS0.7。比较强重复、命中与APnc。

**判据**　同预算仍异号削弱单纯预算说。未同训练或分数标度，不归因监督。

**记录**　同等100名额下强重复47和4，APnc变化−0.058与−0.370，均未异号。这里贪心命中361和388，另一个协议用最大匹配，勿混用。未分离训练差异。

## M28　Q23B

[20261229T233457Z-12d319f3a8cc](../experiments/runs/20261229T233457Z-12d319f3a8cc/) · [completed](../experiments/runs/20261229T233457Z-12d319f3a8cc/end.json) · [计划](../experiments/runs/20261229T233457Z-12d319f3a8cc/plan.json) · [输入](../experiments/runs/20261229T233457Z-12d319f3a8cc/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233457Z-12d319f3a8cc/start.json) · [原始流](../experiments/runs/20261229T233457Z-12d319f3a8cc/streams/) · [输出](../experiments/runs/20261229T233457Z-12d319f3a8cc/outputs/) · [汇总](../experiments/runs/20261229T233457Z-12d319f3a8cc/outputs/summary.json) · [批注](../experiments/runs/20261229T233457Z-12d319f3a8cc/notes/20261229T233530Z-b82d7ba41215.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `38542428f252dbb79a136d785667dc4de3ad2265`，仓库入口 [resolve_detail.py](../resolve_detail.py)。

D256，普通GT。温度1.5。以原分/变换分与原前50/新前50交叉，比较名单和APnc。

**判据**　固定分数只换名单有非零影响支持截断可改变读数。单独报告排序效应，非原论文复现。

**记录**　温度1.5后89图前50共换入123项，固定原分换名单APnc−0.0030，固定原名单换分−0.0761。支持名单改变可贡献差异，本例量小。

## M29　Q02A Q02B Q35A Q35B

[20261229T233504Z-8cd1fffc99cd](../experiments/runs/20261229T233504Z-8cd1fffc99cd/) · [completed](../experiments/runs/20261229T233504Z-8cd1fffc99cd/end.json) · [计划](../experiments/runs/20261229T233504Z-8cd1fffc99cd/plan.json) · [输入](../experiments/runs/20261229T233504Z-8cd1fffc99cd/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233504Z-8cd1fffc99cd/start.json) · [原始流](../experiments/runs/20261229T233504Z-8cd1fffc99cd/streams/) · [输出](../experiments/runs/20261229T233504Z-8cd1fffc99cd/outputs/) · [汇总](../experiments/runs/20261229T233504Z-8cd1fffc99cd/outputs/summary.json) · [批注](../experiments/runs/20261229T233504Z-8cd1fffc99cd/notes/20261229T233530Z-1fe90003d902.json)

上级 `20261228T201819Z-c535523b0ec1`。登记源码 `9b388e46a667351c7737a20165310eda858ad29e`，仓库入口 [resolve_detail.py](../resolve_detail.py)。

RT冻结 T128/P128。重放原四格置信指数及三种损失的P128 AP50、AP75及绝对目标偏差。

**判据**　锁定IoU仍出现目标变化只支持局部反馈。若固定框出现相反AP变化说明无须移动框也可能发生，不代替跨架构。

**记录**　IoU指数1时置信项使目标对IoU绝对偏差由0变0.07954。四格AP约70.173，Focal与VFL严格指标差不足0.001。冻结框且没有原生分配，不能归因论文分歧。

## M30　Q26A Q26B

[20261229T233510Z-9b05754c65b8](../experiments/runs/20261229T233510Z-9b05754c65b8/) · [completed](../experiments/runs/20261229T233510Z-9b05754c65b8/end.json) · [计划](../experiments/runs/20261229T233510Z-9b05754c65b8/plan.json) · [输入](../experiments/runs/20261229T233510Z-9b05754c65b8/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233510Z-9b05754c65b8/start.json) · [原始流](../experiments/runs/20261229T233510Z-9b05754c65b8/streams/) · [输出](../experiments/runs/20261229T233510Z-9b05754c65b8/outputs/) · [汇总](../experiments/runs/20261229T233510Z-9b05754c65b8/outputs/summary.json) · [批注](../experiments/runs/20261229T233510Z-9b05754c65b8/notes/20261229T233531Z-89348e277e7f.json)

上级 `20261228T201819Z-c535523b0ec1`。登记源码 `d7d5cfe8f277d412e15e8fc5d927ae71920fadc4`，仓库入口 [resolve_detail.py](../resolve_detail.py)。

T640 800。固定输出只切换 −p 和 −log p，记录小目标正槽达IoU0.5的增减和重抽区间。

**判据**　区间不跨零说明仅匹配即可改变监督质量，不能裁决原生可学习分配。

**记录**　固定表示只改代价，小目标1654个改配129，47个正槽丢失0.5资格，0个新获。按图重抽净差−64至−32。支持匹配本身改变有效监督的局部预测，未检验N07原生模块。

## M31　F35A F35B F43A F43B

[20261229T233629Z-8b1f1a70b2fe](../experiments/runs/20261229T233629Z-8b1f1a70b2fe/) · [completed](../experiments/runs/20261229T233629Z-8b1f1a70b2fe/end.json) · [计划](../experiments/runs/20261229T233629Z-8b1f1a70b2fe/plan.json) · [输入](../experiments/runs/20261229T233629Z-8b1f1a70b2fe/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233629Z-8b1f1a70b2fe/start.json) · [原始流](../experiments/runs/20261229T233629Z-8b1f1a70b2fe/streams/) · [输出](../experiments/runs/20261229T233629Z-8b1f1a70b2fe/outputs/) · [汇总](../experiments/runs/20261229T233629Z-8b1f1a70b2fe/outputs/summary.json) · [批注](../experiments/runs/20261229T233629Z-8b1f1a70b2fe/notes/20261229T233846Z-99a0ab960c17.json)

上级 `20261229T051710Z-b76181e3d13e`。登记源码 `a7f6d7bb8b38e27cb169aea84d6dd1f4aea2600b`，仓库入口 [resolve_updates.py](../resolve_updates.py)。

P128 原320终点。逐槽交换原已训终点的框与分类分数，按顺序重放四格 AP与AP小。

**判据**　各基准误差超过0.001停止。框或分类哪项单换重现大部分差异只说明端点贡献，不能代替梯度来源。

**记录**　五个端点重放通过。拒配的AP小下降0.06288中，单换框即降0.06232。缺标只换框降0.05099，原删改背景与忽略的两端只换框差不到0.001。端点贡献无法识别训练损失来源，接着换名单。

## M32　F43A F43B F35A F35B

[20261229T233639Z-666ab70aafa7](../experiments/runs/20261229T233639Z-666ab70aafa7/) · [failed](../experiments/runs/20261229T233639Z-666ab70aafa7/end.json) · [计划](../experiments/runs/20261229T233639Z-666ab70aafa7/plan.json) · [输入](../experiments/runs/20261229T233639Z-666ab70aafa7/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233639Z-666ab70aafa7/start.json) · [原始流](../experiments/runs/20261229T233639Z-666ab70aafa7/streams/) · [输出](../experiments/runs/20261229T233639Z-666ab70aafa7/outputs/) · 排除 · [批注](../experiments/runs/20261229T233639Z-666ab70aafa7/notes/20261229T233846Z-53ce253904ef.json)

上级 `20261229T161445Z-b9438978fee2`。登记源码 `2dd83d3e8548db7846c71987abd8e88b74ee7209`，仓库入口 [resolve_updates.py](../resolve_updates.py)。

T128→P128 800冻结输出，固定原顺序和初始指派。。同原88项逐图删除名额，固定两项分母，ignore。仅96维偏置，32步AdamW，学习率.003，裁剪0.1。种子只改名单。

**判据**　L32参考先复核，种子42名单须重合。三名单同向且总体过0.5或小目标过1点才判实用效果，符号反复仅提示名单敏感。不能外推原320。

**记录**　42忽略。完成32步和预测，读取基准时局部数组io遮蔽模块，未得到可采纳端点。保留产物，另立M32R。

## M33　F43A F43B F35A F35B

[20261229T233641Z-ee8656cdd39a](../experiments/runs/20261229T233641Z-ee8656cdd39a/) · [failed](../experiments/runs/20261229T233641Z-ee8656cdd39a/end.json) · [计划](../experiments/runs/20261229T233641Z-ee8656cdd39a/plan.json) · [输入](../experiments/runs/20261229T233641Z-ee8656cdd39a/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233641Z-ee8656cdd39a/start.json) · [原始流](../experiments/runs/20261229T233641Z-ee8656cdd39a/streams/) · [输出](../experiments/runs/20261229T233641Z-ee8656cdd39a/outputs/) · 排除 · [批注](../experiments/runs/20261229T233641Z-ee8656cdd39a/notes/20261229T233847Z-6195d2349ed3.json)

上级 `20261229T161445Z-b9438978fee2`。登记源码 `c549822c6f0c6e83c9a21303f6bd99aa01eff3f8`，仓库入口 [resolve_updates.py](../resolve_updates.py)。

T128→P128 800冻结输出，固定原顺序和初始指派。。同原88项逐图删除名额，固定两项分母，background。仅96维偏置，32步AdamW，学习率.003，裁剪0.1。种子只改名单。

**判据**　L32参考先复核，种子42名单须重合。三名单同向且总体过0.5或小目标过1点才判实用效果，符号反复仅提示名单敏感。不能外推原320。

**记录**　42背景。同一io遮蔽错误，完成32步后无有效汇总，另立M33R。

## M34　F43A F43B F35A F35B

[20261229T233644Z-e7b1fc23a5a8](../experiments/runs/20261229T233644Z-e7b1fc23a5a8/) · [failed](../experiments/runs/20261229T233644Z-e7b1fc23a5a8/end.json) · [计划](../experiments/runs/20261229T233644Z-e7b1fc23a5a8/plan.json) · [输入](../experiments/runs/20261229T233644Z-e7b1fc23a5a8/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233644Z-e7b1fc23a5a8/start.json) · [原始流](../experiments/runs/20261229T233644Z-e7b1fc23a5a8/streams/) · [输出](../experiments/runs/20261229T233644Z-e7b1fc23a5a8/outputs/) · 排除 · [批注](../experiments/runs/20261229T233644Z-e7b1fc23a5a8/notes/20261229T233847Z-07993688e2e9.json)

上级 `20261229T161445Z-b9438978fee2`。登记源码 `943539084e7e3270cf24a5b620bc0cdc7d6c17ce`，仓库入口 [resolve_updates.py](../resolve_updates.py)。

T128→P128 800冻结输出，固定原顺序和初始指派。。同原88项逐图删除名额，固定两项分母，ignore。仅96维偏置，32步AdamW，学习率.003，裁剪0.1。种子只改名单。

**判据**　L32参考先复核，种子42名单须重合。三名单同向且总体过0.5或小目标过1点才判实用效果，符号反复仅提示名单敏感。不能外推原320。

**记录**　137忽略。同一io遮蔽错误，完成32步后无有效汇总，另立M34R。

## M35　F43A F43B F35A F35B

[20261229T233646Z-86d02d8f1b69](../experiments/runs/20261229T233646Z-86d02d8f1b69/) · [failed](../experiments/runs/20261229T233646Z-86d02d8f1b69/end.json) · [计划](../experiments/runs/20261229T233646Z-86d02d8f1b69/plan.json) · [输入](../experiments/runs/20261229T233646Z-86d02d8f1b69/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233646Z-86d02d8f1b69/start.json) · [原始流](../experiments/runs/20261229T233646Z-86d02d8f1b69/streams/) · [输出](../experiments/runs/20261229T233646Z-86d02d8f1b69/outputs/) · 排除 · [批注](../experiments/runs/20261229T233646Z-86d02d8f1b69/notes/20261229T233847Z-26bd0a74406d.json)

上级 `20261229T161445Z-b9438978fee2`。登记源码 `2203e24166799f8958022b27f9386ce7903c0eed`，仓库入口 [resolve_updates.py](../resolve_updates.py)。

T128→P128 800冻结输出，固定原顺序和初始指派。。同原88项逐图删除名额，固定两项分母，background。仅96维偏置，32步AdamW，学习率.003，裁剪0.1。种子只改名单。

**判据**　L32参考先复核，种子42名单须重合。三名单同向且总体过0.5或小目标过1点才判实用效果，符号反复仅提示名单敏感。不能外推原320。

**记录**　137背景。同一io遮蔽错误，完成32步后无有效汇总，另立M35R。

## M36　F43A F43B F35A F35B

[20261229T233648Z-8600f8ec306b](../experiments/runs/20261229T233648Z-8600f8ec306b/) · [failed](../experiments/runs/20261229T233648Z-8600f8ec306b/end.json) · [计划](../experiments/runs/20261229T233648Z-8600f8ec306b/plan.json) · [输入](../experiments/runs/20261229T233648Z-8600f8ec306b/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233648Z-8600f8ec306b/start.json) · [原始流](../experiments/runs/20261229T233648Z-8600f8ec306b/streams/) · [输出](../experiments/runs/20261229T233648Z-8600f8ec306b/outputs/) · 排除 · [批注](../experiments/runs/20261229T233648Z-8600f8ec306b/notes/20261229T233848Z-b22db3d33b69.json)

上级 `20261229T161445Z-b9438978fee2`。登记源码 `c4a8383c2291c8053667e6a5ac60d22b8513014a`，仓库入口 [resolve_updates.py](../resolve_updates.py)。

T128→P128 800冻结输出，固定原顺序和初始指派。。同原88项逐图删除名额，固定两项分母，ignore。仅96维偏置，32步AdamW，学习率.003，裁剪0.1。种子只改名单。

**判据**　L32参考先复核，种子42名单须重合。三名单同向且总体过0.5或小目标过1点才判实用效果，符号反复仅提示名单敏感。不能外推原320。

**记录**　2027忽略。同一io遮蔽错误，完成32步后无有效汇总，另立M36R。

## M37　F43A F43B F35A F35B

[20261229T233650Z-390cac1faadc](../experiments/runs/20261229T233650Z-390cac1faadc/) · [failed](../experiments/runs/20261229T233650Z-390cac1faadc/end.json) · [计划](../experiments/runs/20261229T233650Z-390cac1faadc/plan.json) · [输入](../experiments/runs/20261229T233650Z-390cac1faadc/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233650Z-390cac1faadc/start.json) · [原始流](../experiments/runs/20261229T233650Z-390cac1faadc/streams/) · [输出](../experiments/runs/20261229T233650Z-390cac1faadc/outputs/) · 排除 · [批注](../experiments/runs/20261229T233650Z-390cac1faadc/notes/20261229T233848Z-e7c6e2eaa587.json)

上级 `20261229T161445Z-b9438978fee2`。登记源码 `57ad6406f5915e929a3f36e99383f5533e3a3132`，仓库入口 [resolve_updates.py](../resolve_updates.py)。

T128→P128 800冻结输出，固定原顺序和初始指派。。同原88项逐图删除名额，固定两项分母，background。仅96维偏置，32步AdamW，学习率.003，裁剪0.1。种子只改名单。

**判据**　L32参考先复核，种子42名单须重合。三名单同向且总体过0.5或小目标过1点才判实用效果，符号反复仅提示名单敏感。不能外推原320。

**记录**　2027背景。同一io遮蔽错误，完成32步后无有效汇总，另立M37R。

## M38　F46B Q27A

[20261229T233653Z-98d24b2406f8](../experiments/runs/20261229T233653Z-98d24b2406f8/) · [completed](../experiments/runs/20261229T233653Z-98d24b2406f8/end.json) · [计划](../experiments/runs/20261229T233653Z-98d24b2406f8/plan.json) · [输入](../experiments/runs/20261229T233653Z-98d24b2406f8/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233653Z-98d24b2406f8/start.json) · [原始流](../experiments/runs/20261229T233653Z-98d24b2406f8/streams/) · [输出](../experiments/runs/20261229T233653Z-98d24b2406f8/outputs/) · [汇总](../experiments/runs/20261229T233653Z-98d24b2406f8/outputs/summary.json) · [批注](../experiments/runs/20261229T233653Z-98d24b2406f8/notes/20261229T233848Z-011a4bce6da9.json)

上级 `20261229T031241Z-b6a0330d4bc9`。登记源码 `a62fd44071db5885dbb70b563b2da082bb28f2d6`，仓库入口 [resolve_updates.py](../resolve_updates.py)。

T128 320 记录的四条教师轨迹。读取优选与三条严格配额名单和末层实际槽。早层以已命中同类匹配近似，作等范数0.003独立/共享位移。

**判据**　仅参考名单逐批必等量。可比较子集数随早层能否配对变化，不能据此直接裁决。

**记录**　四臂各478个，能配早层的338/338/335/334。优选独立变化−0.000374，共享−0.000079。各子集不同且第三层槽近似，需同图同尺度配平再看。

## M39　F46B Q27A

[20261229T233654Z-66996f27a598](../experiments/runs/20261229T233654Z-66996f27a598/) · [completed](../experiments/runs/20261229T233654Z-66996f27a598/end.json) · [计划](../experiments/runs/20261229T233654Z-66996f27a598/plan.json) · [输入](../experiments/runs/20261229T233654Z-66996f27a598/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233654Z-66996f27a598/start.json) · [原始流](../experiments/runs/20261229T233654Z-66996f27a598/streams/) · [输出](../experiments/runs/20261229T233654Z-66996f27a598/outputs/) · [汇总](../experiments/runs/20261229T233654Z-66996f27a598/outputs/summary.json) · [批注](../experiments/runs/20261229T233654Z-66996f27a598/notes/20261229T233849Z-30271f5cb2fb.json)

上级 `20261229T030820Z-886c86a6ac33`。登记源码 `c508a0b943ff1ca6a3b90192842a054b785a79c6`，仓库入口 [resolve_updates.py](../resolve_updates.py)。

T128 同图同面积档共同可比对。同一批双层命中中，限确有选择机会的格。优选与相同名额均匀抽取200次对照，比较0.003单次等长独立和组内合方向更新。

**判据**　优选相对随机在独立时损失差区间负，共享时跨零，才支持抵消线索。无共同支持或代理不外推。

**记录**　同图面积分层67图195名额。独立与共享的优选减随机总L1差重抽区间均负，共享未消失。削弱完全抵消，仍缺真实早层指派及跨步方向。

## M40　F37A

[20261229T233657Z-06a3bac68522](../experiments/runs/20261229T233657Z-06a3bac68522/) · [completed](../experiments/runs/20261229T233657Z-06a3bac68522/end.json) · [计划](../experiments/runs/20261229T233657Z-06a3bac68522/plan.json) · [输入](../experiments/runs/20261229T233657Z-06a3bac68522/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233657Z-06a3bac68522/start.json) · [原始流](../experiments/runs/20261229T233657Z-06a3bac68522/streams/) · [输出](../experiments/runs/20261229T233657Z-06a3bac68522/outputs/) · [汇总](../experiments/runs/20261229T233657Z-06a3bac68522/outputs/summary.json) · [批注](../experiments/runs/20261229T233657Z-06a3bac68522/notes/20261229T233849Z-ebe0701e8a26.json)

上级 `20261228T201819Z-c535523b0ec1`。登记源码 `b8ca19eac7811b742c62ba15b25f6fee30493d05`，仓库入口 [resolve_updates.py](../resolve_updates.py)。

T512 除最早32图，P128。对新480图取归档最近替代，固定差额每变更目标不超过0.13517，四图一批重算相对P128的偏置梯度余弦。

**判据**　剔除无干预批次。按批重抽区间全正才支持偏置层方向。原整头另列。

**记录**　排除首32图，84个有效批次中35批改善，均值−0.025，区间−0.082到+0.035。偏置层不能支持持续改善，原整头需新批次。

## M32R　F43A F43B F35A F35B

[20261229T233807Z-6d222cd3041c](../experiments/runs/20261229T233807Z-6d222cd3041c/) · [completed](../experiments/runs/20261229T233807Z-6d222cd3041c/end.json) · [计划](../experiments/runs/20261229T233807Z-6d222cd3041c/plan.json) · [输入](../experiments/runs/20261229T233807Z-6d222cd3041c/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233807Z-6d222cd3041c/start.json) · [原始流](../experiments/runs/20261229T233807Z-6d222cd3041c/streams/) · [输出](../experiments/runs/20261229T233807Z-6d222cd3041c/outputs/) · [汇总](../experiments/runs/20261229T233807Z-6d222cd3041c/outputs/summary.json) · [批注](../experiments/runs/20261229T233807Z-6d222cd3041c/notes/20261229T233849Z-e6321085c930.json)

上级 `20261229T233639Z-666ab70aafa7`。登记源码 `eb99875f74350811a03e27792b4d8de8c27e7346`，仓库入口 [resolve_updates_retry.py](../resolve_updates_retry.py)。

T128→P128 800冻结输出，固定原顺序和初始指派。。同原88项逐图删除名额，固定两项分母，ignore。仅96维偏置，32步AdamW，学习率.003，裁剪0.1。种子只改名单。

**判据**　L32参考先复核，种子42名单须重合。三名单同向且总体过0.5或小目标过1点才判实用效果，符号反复仅提示名单敏感。不能外推原320。

**记录**　42忽略。名单复核一致，AP65.714，AP小35.682。与基准差均为负，未过实用阈值。比较同名单背景和其他名单。

## M33R　F43A F43B F35A F35B

[20261229T233810Z-d4a9b87826af](../experiments/runs/20261229T233810Z-d4a9b87826af/) · [completed](../experiments/runs/20261229T233810Z-d4a9b87826af/end.json) · [计划](../experiments/runs/20261229T233810Z-d4a9b87826af/plan.json) · [输入](../experiments/runs/20261229T233810Z-d4a9b87826af/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233810Z-d4a9b87826af/start.json) · [原始流](../experiments/runs/20261229T233810Z-d4a9b87826af/streams/) · [输出](../experiments/runs/20261229T233810Z-d4a9b87826af/outputs/) · [汇总](../experiments/runs/20261229T233810Z-d4a9b87826af/outputs/summary.json) · [批注](../experiments/runs/20261229T233810Z-d4a9b87826af/notes/20261229T233850Z-5576a5c43542.json)

上级 `20261229T233641Z-ee8656cdd39a`。登记源码 `5b169b49646e55685afe4b9645f240c8a0bce5bf`，仓库入口 [resolve_updates_retry.py](../resolve_updates_retry.py)。

T128→P128 800冻结输出，固定原顺序和初始指派。。同原88项逐图删除名额，固定两项分母，background。仅96维偏置，32步AdamW，学习率.003，裁剪0.1。种子只改名单。

**判据**　L32参考先复核，种子42名单须重合。三名单同向且总体过0.5或小目标过1点才判实用效果，符号反复仅提示名单敏感。不能外推原320。

**记录**　42背景。AP65.718，AP小35.685。与忽略近似，不能外推320原头。比较另两名单。

## M34R　F43A F43B F35A F35B

[20261229T233814Z-6e6fe2ffba61](../experiments/runs/20261229T233814Z-6e6fe2ffba61/) · [completed](../experiments/runs/20261229T233814Z-6e6fe2ffba61/end.json) · [计划](../experiments/runs/20261229T233814Z-6e6fe2ffba61/plan.json) · [输入](../experiments/runs/20261229T233814Z-6e6fe2ffba61/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233814Z-6e6fe2ffba61/start.json) · [原始流](../experiments/runs/20261229T233814Z-6e6fe2ffba61/streams/) · [输出](../experiments/runs/20261229T233814Z-6e6fe2ffba61/outputs/) · [汇总](../experiments/runs/20261229T233814Z-6e6fe2ffba61/outputs/summary.json) · [批注](../experiments/runs/20261229T233814Z-6e6fe2ffba61/notes/20261229T233850Z-438109c6534b.json)

上级 `20261229T233644Z-e7b1fc23a5a8`。登记源码 `9458e877c9568a82da515e049d7fd9895226fd08`，仓库入口 [resolve_updates_retry.py](../resolve_updates_retry.py)。

T128→P128 800冻结输出，固定原顺序和初始指派。。同原88项逐图删除名额，固定两项分母，ignore。仅96维偏置，32步AdamW，学习率.003，裁剪0.1。种子只改名单。

**判据**　L32参考先复核，种子42名单须重合。三名单同向且总体过0.5或小目标过1点才判实用效果，符号反复仅提示名单敏感。不能外推原320。

**记录**　137忽略。AP65.946，AP小36.072。相对基准转正，提示名单敏感，幅度未过线。比较同名单背景。

## M35R　F43A F43B F35A F35B

[20261229T233817Z-682283207b3b](../experiments/runs/20261229T233817Z-682283207b3b/) · [completed](../experiments/runs/20261229T233817Z-682283207b3b/end.json) · [计划](../experiments/runs/20261229T233817Z-682283207b3b/plan.json) · [输入](../experiments/runs/20261229T233817Z-682283207b3b/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233817Z-682283207b3b/start.json) · [原始流](../experiments/runs/20261229T233817Z-682283207b3b/streams/) · [输出](../experiments/runs/20261229T233817Z-682283207b3b/outputs/) · [汇总](../experiments/runs/20261229T233817Z-682283207b3b/outputs/summary.json) · [批注](../experiments/runs/20261229T233817Z-682283207b3b/notes/20261229T233850Z-993748e53e53.json)

上级 `20261229T233646Z-86d02d8f1b69`。登记源码 `f1fb56570242721ecd033854a152b45a6e4b0ef2`，仓库入口 [resolve_updates_retry.py](../resolve_updates_retry.py)。

T128→P128 800冻结输出，固定原顺序和初始指派。。同原88项逐图删除名额，固定两项分母，background。仅96维偏置，32步AdamW，学习率.003，裁剪0.1。种子只改名单。

**判据**　L32参考先复核，种子42名单须重合。三名单同向且总体过0.5或小目标过1点才判实用效果，符号反复仅提示名单敏感。不能外推原320。

**记录**　137背景。AP65.946，AP小36.072。方向与忽略相同，固定偏置不能判别原头。

## M36R　F43A F43B F35A F35B

[20261229T233820Z-133a4efcca90](../experiments/runs/20261229T233820Z-133a4efcca90/) · [completed](../experiments/runs/20261229T233820Z-133a4efcca90/end.json) · [计划](../experiments/runs/20261229T233820Z-133a4efcca90/plan.json) · [输入](../experiments/runs/20261229T233820Z-133a4efcca90/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233820Z-133a4efcca90/start.json) · [原始流](../experiments/runs/20261229T233820Z-133a4efcca90/streams/) · [输出](../experiments/runs/20261229T233820Z-133a4efcca90/outputs/) · [汇总](../experiments/runs/20261229T233820Z-133a4efcca90/outputs/summary.json) · [批注](../experiments/runs/20261229T233820Z-133a4efcca90/notes/20261229T233851Z-6fe47acf77e2.json)

上级 `20261229T233648Z-8600f8ec306b`。登记源码 `f60a1bb331816d3912df5cce63a06bdbaf896b82`，仓库入口 [resolve_updates_retry.py](../resolve_updates_retry.py)。

T128→P128 800冻结输出，固定原顺序和初始指派。。同原88项逐图删除名额，固定两项分母，ignore。仅96维偏置，32步AdamW，学习率.003，裁剪0.1。种子只改名单。

**判据**　L32参考先复核，种子42名单须重合。三名单同向且总体过0.5或小目标过1点才判实用效果，符号反复仅提示名单敏感。不能外推原320。

**记录**　2027忽略。AP65.863，AP小35.869。相对基准略负。需原头同种子再检。

## M37R　F43A F43B F35A F35B

[20261229T233824Z-0dec59b13554](../experiments/runs/20261229T233824Z-0dec59b13554/) · [completed](../experiments/runs/20261229T233824Z-0dec59b13554/end.json) · [计划](../experiments/runs/20261229T233824Z-0dec59b13554/plan.json) · [输入](../experiments/runs/20261229T233824Z-0dec59b13554/inputs.jsonl) · [启动与环境](../experiments/runs/20261229T233824Z-0dec59b13554/start.json) · [原始流](../experiments/runs/20261229T233824Z-0dec59b13554/streams/) · [输出](../experiments/runs/20261229T233824Z-0dec59b13554/outputs/) · [汇总](../experiments/runs/20261229T233824Z-0dec59b13554/outputs/summary.json) · [批注](../experiments/runs/20261229T233824Z-0dec59b13554/notes/20261229T233851Z-09f9fdfc452e.json)

上级 `20261229T233650Z-390cac1faadc`。登记源码 `5608f4af60be4cdd341dc918682a8378c3a229cb`，仓库入口 [resolve_updates_retry.py](../resolve_updates_retry.py)。

T128→P128 800冻结输出，固定原顺序和初始指派。。同原88项逐图删除名额，固定两项分母，background。仅96维偏置，32步AdamW，学习率.003，裁剪0.1。种子只改名单。

**判据**　L32参考先复核，种子42名单须重合。三名单同向且总体过0.5或小目标过1点才判实用效果，符号反复仅提示名单敏感。不能外推原320。

**记录**　2027背景。AP65.866，AP小35.871。三名单两负一正，均未过实用阈值，原320需单独复核。

## N01　F42A Q24A

[20261230T022002Z-70035593c6d8](../experiments/runs/20261230T022002Z-70035593c6d8/) · [completed](../experiments/runs/20261230T022002Z-70035593c6d8/end.json) · [计划](../experiments/runs/20261230T022002Z-70035593c6d8/plan.json) · [输入](../experiments/runs/20261230T022002Z-70035593c6d8/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022002Z-70035593c6d8/start.json) · [原始流](../experiments/runs/20261230T022002Z-70035593c6d8/streams/) · [输出](../experiments/runs/20261230T022002Z-70035593c6d8/outputs/) · [汇总](../experiments/runs/20261230T022002Z-70035593c6d8/outputs/summary.json) · [批注](../experiments/runs/20261230T022002Z-70035593c6d8/notes/20261230T024204Z-c93d473a15d1.json)

上级 `—`。登记源码 `6c92410b53d41d70392cb94889ce2f9fa4a2bda4`，仓库入口 [dev_replay.py](../dev_replay.py)。

P128。换入出目标按候选数过零分类

**判据**　若全部换入均由无到有则削弱纯重复，否则只报告

**记录**　换入5项全部从0变有候选，换出5项全部降到0。仅9图，削弱绝无救回，不能估计额外监督冗余比例。

## N02　F19A Q15A

[20261230T022004Z-5dd07be1bc5d](../experiments/runs/20261230T022004Z-5dd07be1bc5d/) · [completed](../experiments/runs/20261230T022004Z-5dd07be1bc5d/end.json) · [计划](../experiments/runs/20261230T022004Z-5dd07be1bc5d/plan.json) · [输入](../experiments/runs/20261230T022004Z-5dd07be1bc5d/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022004Z-5dd07be1bc5d/start.json) · [原始流](../experiments/runs/20261230T022004Z-5dd07be1bc5d/streams/) · [输出](../experiments/runs/20261230T022004Z-5dd07be1bc5d/outputs/) · [汇总](../experiments/runs/20261230T022004Z-5dd07be1bc5d/outputs/summary.json) · [批注](../experiments/runs/20261230T022004Z-5dd07be1bc5d/notes/20261230T024204Z-4887cc17da59.json)

上级 `—`。登记源码 `2906ec886b40849b1b82a755c9c279bd62dbaae1`，仓库入口 [dev_replay.py](../dev_replay.py)。

D64。去掉中位并列，K25/50/75高减低每图收益

**判据**　K25区间全正支持冗余富集，全负削弱

**记录**　K25剔除中位并列后，高冗余28图净增1，低冗余31图净增3，组间每图差区间−0.269至0.146。K50、75亦跨零。

## N03　F21A F21B F20B

[20261230T022005Z-06098f37680d](../experiments/runs/20261230T022005Z-06098f37680d/) · [completed](../experiments/runs/20261230T022005Z-06098f37680d/end.json) · [计划](../experiments/runs/20261230T022005Z-06098f37680d/plan.json) · [输入](../experiments/runs/20261230T022005Z-06098f37680d/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022005Z-06098f37680d/start.json) · [原始流](../experiments/runs/20261230T022005Z-06098f37680d/streams/) · [输出](../experiments/runs/20261230T022005Z-06098f37680d/outputs/) · 排除 · [批注](../experiments/runs/20261230T022005Z-06098f37680d/notes/20261230T022126Z-8f840b1130ec.json)

上级 `—`。登记源码 `85a69808be5a27023df0fbb1709e7dd8fef2dbf8`，仓库入口 [dev_replay.py](../dev_replay.py)。

D64。四格严格覆盖、强重复、强非重复误报交互及分数调配严格净差

**判据**　严格覆盖交互正且强重复负支持释放，严格净损失只支持定位分量

**记录**　原重抽区间误合并多列。沿用原抽样逐列取分位数，原执行排除。

## N04　F25B Q18A Q18B

[20261230T022007Z-0e17178d5091](../experiments/runs/20261230T022007Z-0e17178d5091/) · [completed](../experiments/runs/20261230T022007Z-0e17178d5091/end.json) · [计划](../experiments/runs/20261230T022007Z-0e17178d5091/plan.json) · [输入](../experiments/runs/20261230T022007Z-0e17178d5091/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022007Z-0e17178d5091/start.json) · [原始流](../experiments/runs/20261230T022007Z-0e17178d5091/streams/) · [输出](../experiments/runs/20261230T022007Z-0e17178d5091/outputs/) · 排除 · [批注](../experiments/runs/20261230T022007Z-0e17178d5091/notes/20261230T022126Z-a7d1e5dd6441.json)

上级 `—`。登记源码 `b44c9772a7997ba21da8a89d907157912b4e15f3`，仓库入口 [dev_replay.py](../dev_replay.py)。

D32。同图同覆盖目标、响应与随机及真值优先比较，复评APnc

**判据**　响应总体命中及APnc均胜随机支持局部排序，同覆盖只作关联

**记录**　原重抽区间误合并多列。沿用原抽样逐列取分位数，原执行排除。

## N05　F08B

[20261230T022010Z-a606cd7cb905](../experiments/runs/20261230T022010Z-a606cd7cb905/) · [completed](../experiments/runs/20261230T022010Z-a606cd7cb905/end.json) · [计划](../experiments/runs/20261230T022010Z-a606cd7cb905/plan.json) · [输入](../experiments/runs/20261230T022010Z-a606cd7cb905/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022010Z-a606cd7cb905/start.json) · [原始流](../experiments/runs/20261230T022010Z-a606cd7cb905/streams/) · [输出](../experiments/runs/20261230T022010Z-a606cd7cb905/outputs/) · [汇总](../experiments/runs/20261230T022010Z-a606cd7cb905/outputs/summary.json) · [批注](../experiments/runs/20261230T022010Z-a606cd7cb905/notes/20261230T024204Z-dfaf3552728a.json)

上级 `—`。登记源码 `02793bfc4898e7a1ff98d8c63115df3fc309c0cc`，仓库入口 [dev_replay.py](../dev_replay.py)。

D256。同图同目标，截边重配与内区锁配扩缩差，统计十阈值覆盖

**判据**　锁配每目标平均差缩半且差中差区间为正支持混杂，反方向显著削弱

**记录**　十阈值扩减缩归一差，重配381/18610，内区锁配177/11570。半数重配差减锁配差区间−0.01135至0.00058，不能确认缩半。该量非AP。

## N06　F17B

[20261230T022013Z-a234f78bf31f](../experiments/runs/20261230T022013Z-a234f78bf31f/) · [completed](../experiments/runs/20261230T022013Z-a234f78bf31f/end.json) · [计划](../experiments/runs/20261230T022013Z-a234f78bf31f/plan.json) · [输入](../experiments/runs/20261230T022013Z-a234f78bf31f/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022013Z-a234f78bf31f/start.json) · [原始流](../experiments/runs/20261230T022013Z-a234f78bf31f/streams/) · [输出](../experiments/runs/20261230T022013Z-a234f78bf31f/outputs/) · [汇总](../experiments/runs/20261230T022013Z-a234f78bf31f/outputs/summary.json) · [批注](../experiments/runs/20261230T022013Z-a234f78bf31f/notes/20261230T024205Z-b4a305e70299.json)

上级 `—`。登记源码 `b7ad6435c50e6148078f281c5000fd89f9ca534c`，仓库入口 [dev_replay.py](../dev_replay.py)。

D256 T640。同图同类同尺寸比较全匹配入选目标掉出前50风险，按图等权

**判据**　两集风险差区间全正支持，两集全负削弱

**记录**　同图同类同尺寸近邻减孤立截断风险，D256可配40图，区间−20.57至2.50个百分点，T640可配96图，−8.78至4.71个百分点。两者均跨零。

## N07　F29A F29B Q14A Q32A Q32B

[20261230T022015Z-386b4cb51a15](../experiments/runs/20261230T022015Z-386b4cb51a15/) · [completed](../experiments/runs/20261230T022015Z-386b4cb51a15/end.json) · [计划](../experiments/runs/20261230T022015Z-386b4cb51a15/plan.json) · [输入](../experiments/runs/20261230T022015Z-386b4cb51a15/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022015Z-386b4cb51a15/start.json) · [原始流](../experiments/runs/20261230T022015Z-386b4cb51a15/streams/) · [输出](../experiments/runs/20261230T022015Z-386b4cb51a15/outputs/) · [汇总](../experiments/runs/20261230T022015Z-386b4cb51a15/outputs/summary.json) · [批注](../experiments/runs/20261230T022015Z-386b4cb51a15/notes/20261230T024205Z-926a2d4715a1.json)

上级 `—`。登记源码 `13c7636a4e9f18ff7c036f0cb33740990c5a6525`，仓库入口 [dev_replay.py](../dev_replay.py)。

D64。只追踪强整图严格大目标真正终点丢失，逐目标查原始池和NMS，比较密度与最高分窗独有新增

**判据**　缺框或合并过半支持相应局部路径，最高分不能替代学习器

**记录**　四窗严格大目标终点丢10，其中原池无匹配3、NMS丢3、截断丢4。最高分与密度相对低分整图新增分别独有7、10，共13。最高分规则不能代表学习选窗器。

## N08　Q38A Q38B F20B

[20261230T022020Z-1a198715e05d](../experiments/runs/20261230T022020Z-1a198715e05d/) · [completed](../experiments/runs/20261230T022020Z-1a198715e05d/end.json) · [计划](../experiments/runs/20261230T022020Z-1a198715e05d/plan.json) · [输入](../experiments/runs/20261230T022020Z-1a198715e05d/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022020Z-1a198715e05d/start.json) · [原始流](../experiments/runs/20261230T022020Z-1a198715e05d/streams/) · [输出](../experiments/runs/20261230T022020Z-1a198715e05d/outputs/) · [汇总](../experiments/runs/20261230T022020Z-1a198715e05d/outputs/summary.json) · [批注](../experiments/runs/20261230T022020Z-1a198715e05d/notes/20261230T024205Z-e54c6af9abc7.json)

上级 `—`。登记源码 `7029548b980470e9898af6cca93ba00c41d9ed78`，仓库入口 [dev_replay.py](../dev_replay.py)。

D64。固定类权后分尺寸统计分数配额相对固定的宽严召回

**判据**　类别宏均值反号仅支持构成敏感性，不推原论文

**记录**　小目标严格召回差按实例+0.60个百分点，31类等权−5.53个百分点。宽松差仍为+4.82和+4.66个百分点。仅提示类别构成敏感，不能解释Pix2seq。

## N09　F03A F04A Q12B

[20261230T022022Z-e5e7e9f99b51](../experiments/runs/20261230T022022Z-e5e7e9f99b51/) · [completed](../experiments/runs/20261230T022022Z-e5e7e9f99b51/end.json) · [计划](../experiments/runs/20261230T022022Z-e5e7e9f99b51/plan.json) · [输入](../experiments/runs/20261230T022022Z-e5e7e9f99b51/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022022Z-e5e7e9f99b51/start.json) · [原始流](../experiments/runs/20261230T022022Z-e5e7e9f99b51/streams/) · [输出](../experiments/runs/20261230T022022Z-e5e7e9f99b51/outputs/) · [汇总](../experiments/runs/20261230T022022Z-e5e7e9f99b51/outputs/summary.json) · [批注](../experiments/runs/20261230T022022Z-e5e7e9f99b51/notes/20261230T024206Z-cc69c4efc807.json)

上级 `—`。登记源码 `c66ab126e8ebe7aea16f871b3fb458dfafab979b`，仓库入口 [dev_replay.py](../dev_replay.py)。

D256。中间层原槽首次过线丢失时区分全槽有框、同类合格与前50匹配，并扫双漏最佳IoU

**判据**　先丢原槽且同类仍有替补过半支持先后，几何回退少于20图不判

**记录**　12次几何回退中原槽首次失格时仍有框、同类框、前50替补各2次。358个双漏中111个六层最佳IoU低于0.3，151个低于0.4。仅11图发生几何回退。

## N10　F02B

[20261230T022024Z-239ffc9ca967](../experiments/runs/20261230T022024Z-239ffc9ca967/) · [completed](../experiments/runs/20261230T022024Z-239ffc9ca967/end.json) · [计划](../experiments/runs/20261230T022024Z-239ffc9ca967/plan.json) · [输入](../experiments/runs/20261230T022024Z-239ffc9ca967/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022024Z-239ffc9ca967/start.json) · [原始流](../experiments/runs/20261230T022024Z-239ffc9ca967/streams/) · [输出](../experiments/runs/20261230T022024Z-239ffc9ca967/outputs/) · [汇总](../experiments/runs/20261230T022024Z-239ffc9ca967/outputs/summary.json) · [批注](../experiments/runs/20261230T022024Z-239ffc9ca967/notes/20261230T024206Z-495d467e753a.json)

上级 `—`。登记源码 `891589eb30d54618e526971cca5eb160d17a44a9`，仓库入口 [dev_replay.py](../dev_replay.py)。

D256。逐图重抽比较原始和同密度近邻分层回退率差

**判据**　缩小过半且近邻更多支持，缩小不足一半的区间上界也未达线削弱强版本

**记录**　密度档和同类近邻直接标准化后，小减非小回退差区间+1.84至+6.25个百分点，原差一半减调整差为−3.40至−0.92个百分点。削弱缩半预测。按原28次回退计。

## N03R　F21A F21B F20B

[20261230T022127Z-e699ec5695e2](../experiments/runs/20261230T022127Z-e699ec5695e2/) · [completed](../experiments/runs/20261230T022127Z-e699ec5695e2/end.json) · [计划](../experiments/runs/20261230T022127Z-e699ec5695e2/plan.json) · [输入](../experiments/runs/20261230T022127Z-e699ec5695e2/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022127Z-e699ec5695e2/start.json) · [原始流](../experiments/runs/20261230T022127Z-e699ec5695e2/streams/) · [输出](../experiments/runs/20261230T022127Z-e699ec5695e2/outputs/) · [汇总](../experiments/runs/20261230T022127Z-e699ec5695e2/outputs/summary.json) · [批注](../experiments/runs/20261230T022127Z-e699ec5695e2/notes/20261230T024206Z-ff51d8524e69.json)

上级 `20261230T022005Z-06098f37680d`。登记源码 `c886fac3e4055cf004624ea2b04b7d1bdd754b17`，仓库入口 [dev_replay.py](../dev_replay.py)。

D64。四格严格覆盖、强重复、强非重复误报交互及分数调配严格净差

**判据**　严格覆盖交互正且强重复负支持释放，严格净损失只支持定位分量

**记录**　严格覆盖交互+1，区间−6至8，强重复交互+4，区间−3至12。分数调配强非重复误报+48，区间22至78，严格覆盖+3，区间−4至10。只用普通标注。

## N04R　F25B Q18A Q18B

[20261230T022128Z-6cb90b393a20](../experiments/runs/20261230T022128Z-6cb90b393a20/) · [completed](../experiments/runs/20261230T022128Z-6cb90b393a20/end.json) · [计划](../experiments/runs/20261230T022128Z-6cb90b393a20/plan.json) · [输入](../experiments/runs/20261230T022128Z-6cb90b393a20/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022128Z-6cb90b393a20/start.json) · [原始流](../experiments/runs/20261230T022128Z-6cb90b393a20/streams/) · [输出](../experiments/runs/20261230T022128Z-6cb90b393a20/outputs/) · [汇总](../experiments/runs/20261230T022128Z-6cb90b393a20/outputs/summary.json) · [批注](../experiments/runs/20261230T022128Z-6cb90b393a20/notes/20261230T024207Z-b42f814ab276.json)

上级 `20261230T022007Z-0e17178d5091`。登记源码 `bc023990f71c6ade908bde29f5a7f87c1cda4524`，仓库入口 [dev_replay.py](../dev_replay.py)。

D32。同图同覆盖目标、响应与随机及真值优先比较，复评APnc

**判据**　响应总体命中及APnc均胜随机支持局部排序，同覆盖只作关联

**记录**　响应、随机、真值优先命中97、69、84，APnc为16.34、14.76、16.56。响应与随机共同覆盖164个目标，净多中23，图重抽约10至39。小目标净多3，区间−4至10。同覆盖仍有选择偏差。

## N11　F23A F23B Q17B

[20261230T022237Z-5bd554f1a88c](../experiments/runs/20261230T022237Z-5bd554f1a88c/) · [completed](../experiments/runs/20261230T022237Z-5bd554f1a88c/end.json) · [计划](../experiments/runs/20261230T022237Z-5bd554f1a88c/plan.json) · [输入](../experiments/runs/20261230T022237Z-5bd554f1a88c/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022237Z-5bd554f1a88c/start.json) · [原始流](../experiments/runs/20261230T022237Z-5bd554f1a88c/streams/) · [输出](../experiments/runs/20261230T022237Z-5bd554f1a88c/outputs/) · [汇总](../experiments/runs/20261230T022237Z-5bd554f1a88c/outputs/summary.json) · [批注](../experiments/runs/20261230T022237Z-5bd554f1a88c/notes/20261230T024207Z-96fad326ba87.json)

上级 `—`。登记源码 `bef575ec30a194bfa7112866bbeede88f265c012`，仓库入口 [dev_forward.py](../dev_forward.py)。

D32。后三层同槽、同槽按当前全注意力逐槽等范数、等范数随机方向

**判据**　匹配范数恢复至少半数APnc差支持幅度。恢复不足一半且换方向再差至少1点支持方向。

**记录**　D32同槽APnc 49.80，逐槽等幅54.63，全模型57.04，等幅随机54.77。幅度恢复约67%损伤，两种等幅都只命中180，全模型190。支持幅度，方向差未达线。

## N12　F24B

[20261230T022402Z-354d5af8285a](../experiments/runs/20261230T022402Z-354d5af8285a/) · [completed](../experiments/runs/20261230T022402Z-354d5af8285a/end.json) · [计划](../experiments/runs/20261230T022402Z-354d5af8285a/plan.json) · [输入](../experiments/runs/20261230T022402Z-354d5af8285a/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022402Z-354d5af8285a/start.json) · [原始流](../experiments/runs/20261230T022402Z-354d5af8285a/streams/) · [输出](../experiments/runs/20261230T022402Z-354d5af8285a/outputs/) · [汇总](../experiments/runs/20261230T022402Z-354d5af8285a/outputs/summary.json) · [批注](../experiments/runs/20261230T022402Z-354d5af8285a/notes/20261230T024207Z-03d46a0bcfc5.json)

上级 `—`。登记源码 `4d0c12c82f827256d55172daddfc396d7b69f605`，仓库入口 [dev_forward.py](../dev_forward.py)。

D32。后三层30%投影掩码，原42及137、2027、313、701

**判据**　若至少两颗新种子高分原TP仍匹配不足95%或APnc降超1点，支持掩码敏感。全过稳定门槛且低分重复占增量多数削弱偶然版本。

**记录**　五种掩码保留原强命中163–166/166。四个新种子仅2027下降超过1点APnc，另三颗未超过。既不到两颗又非全部稳定，掩码偶然性未决。

## N13　F25B Q18A

[20261230T022603Z-8901c057a7d1](../experiments/runs/20261230T022603Z-8901c057a7d1/) · [completed](../experiments/runs/20261230T022603Z-8901c057a7d1/end.json) · [计划](../experiments/runs/20261230T022603Z-8901c057a7d1/plan.json) · [输入](../experiments/runs/20261230T022603Z-8901c057a7d1/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022603Z-8901c057a7d1/start.json) · [原始流](../experiments/runs/20261230T022603Z-8901c057a7d1/streams/) · [输出](../experiments/runs/20261230T022603Z-8901c057a7d1/outputs/) · [汇总](../experiments/runs/20261230T022603Z-8901c057a7d1/outputs/summary.json) · [批注](../experiments/runs/20261230T022603Z-8901c057a7d1/notes/20261230T024207Z-192d7d8f7e75.json)

上级 `—`。登记源码 `d0fe353b6a3d9b34814e64b34f314ec944d31fed`，仓库入口 [dev_forward.py](../dev_forward.py)。

D32。第2–6编码层固定30%，所有有格点目标保底，同额按距最近GT中心近、随机、远补充

**判据**　近距组命中及APnc均高于另外两组支持局部上下文线索，反向削弱。特权诊断。

**记录**　同样保底和30%预算，近、随机、远补位分别命中96、78、40，APnc 13.94、14.17、8.85。近距未同时胜随机，不能归因上下文。

## N15　F43A F43B

[20261230T022823Z-a8a80ddc6b42](../experiments/runs/20261230T022823Z-a8a80ddc6b42/) · [completed](../experiments/runs/20261230T022823Z-a8a80ddc6b42/end.json) · [计划](../experiments/runs/20261230T022823Z-a8a80ddc6b42/plan.json) · [输入](../experiments/runs/20261230T022823Z-a8a80ddc6b42/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022823Z-a8a80ddc6b42/start.json) · [原始流](../experiments/runs/20261230T022823Z-a8a80ddc6b42/streams/) · [输出](../experiments/runs/20261230T022823Z-a8a80ddc6b42/outputs/) · [汇总](../experiments/runs/20261230T022823Z-a8a80ddc6b42/outputs/summary.json) · [批注](../experiments/runs/20261230T022823Z-a8a80ddc6b42/notes/20261230T024208Z-ead49bd11dca.json)

上级 `—`。登记源码 `1e419dbcdaa578a004aec0a0517a001dfb394ad8`，仓库入口 [dev_mass.py](../dev_mass.py)。

T128→P128 800冻结输出，固定原顺序和初始指派。。M32R同图同分母，将删掉的正例质量均摊到该图所有正例，分类与回归同步降权，保留背景。

**判据**　若AP与AP小均复现三名单的方向且总体超0.5或小目标超1点才支持实用增益，否则不判。

**记录**　固定分母均摊88项正质量降权，AP 65.900→65.717，AP小35.884→35.819，命中765→764。未达到实用幅度，不能解释原320正增益。

## N16　F49A

[20261230T022828Z-c30cd6183a9e](../experiments/runs/20261230T022828Z-c30cd6183a9e/) · [completed](../experiments/runs/20261230T022828Z-c30cd6183a9e/end.json) · [计划](../experiments/runs/20261230T022828Z-c30cd6183a9e/plan.json) · [输入](../experiments/runs/20261230T022828Z-c30cd6183a9e/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022828Z-c30cd6183a9e/start.json) · [原始流](../experiments/runs/20261230T022828Z-c30cd6183a9e/streams/) · [输出](../experiments/runs/20261230T022828Z-c30cd6183a9e/outputs/) · [汇总](../experiments/runs/20261230T022828Z-c30cd6183a9e/outputs/summary.json) · [批注](../experiments/runs/20261230T022828Z-c30cd6183a9e/notes/20261230T024208Z-fca48b75d476.json)

上级 `—`。登记源码 `7e7bb5b3937468eb6b0202e57199c36d57bc0b9d`，仓库入口 [dev_more.py](../dev_more.py)。

D64 原GT，不计 crowd。APnc 仅作敏感性分析。。每类先保一个最高分再按全局排名补足100，与直接前100配对，T640类频中位划尾类。

**判据**　尾类净新增区间全正支持局部可恢复，只有个案不判总体。

**记录**　RT同额100先留类内第一，389→391，救回两项均属代理低频，未丢旧命中。图重抽净差0至5，未过全正线。

## N17A　F08B F08A

[20261230T022831Z-b736ca398e9e](../experiments/runs/20261230T022831Z-b736ca398e9e/) · [completed](../experiments/runs/20261230T022831Z-b736ca398e9e/end.json) · [计划](../experiments/runs/20261230T022831Z-b736ca398e9e/plan.json) · [输入](../experiments/runs/20261230T022831Z-b736ca398e9e/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022831Z-b736ca398e9e/start.json) · [原始流](../experiments/runs/20261230T022831Z-b736ca398e9e/streams/) · [输出](../experiments/runs/20261230T022831Z-b736ca398e9e/outputs/) · [汇总](../experiments/runs/20261230T022831Z-b736ca398e9e/outputs/summary.json) · [批注](../experiments/runs/20261230T022831Z-b736ca398e9e/notes/20261230T024208Z-84e312eed45e.json)

上级 `—`。登记源码 `e0fa4eaf9d1b897074ebdb176306e8ae481a7f3f`，仓库入口 [dev_more.py](../dev_more.py)。

D256。逐图固定中心缩放1.05，裁剪True，重配APnc、AP50nc、AP75nc。

**判据**　若取消裁边或换互逆倍率后APnc差缩半支持对应混杂，面积分组不能由总APnc识别。

**记录**　扩1.05并裁边，APnc 43.486，AP75nc 47.380。与互逆缩放差1.086点。

## N17B　F08B F08A

[20261230T022835Z-51fd35d649a2](../experiments/runs/20261230T022835Z-51fd35d649a2/) · [completed](../experiments/runs/20261230T022835Z-51fd35d649a2/end.json) · [计划](../experiments/runs/20261230T022835Z-51fd35d649a2/plan.json) · [输入](../experiments/runs/20261230T022835Z-51fd35d649a2/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022835Z-51fd35d649a2/start.json) · [原始流](../experiments/runs/20261230T022835Z-51fd35d649a2/streams/) · [输出](../experiments/runs/20261230T022835Z-51fd35d649a2/outputs/) · [汇总](../experiments/runs/20261230T022835Z-51fd35d649a2/outputs/summary.json) · [批注](../experiments/runs/20261230T022835Z-51fd35d649a2/notes/20261230T024209Z-bc07e17fa349.json)

上级 `—`。登记源码 `19d0d7d9e561aa66e36a818e7d3bcb23d9062a59`，仓库入口 [dev_more.py](../dev_more.py)。

D256。逐图固定中心缩放0.9523809523809523，裁剪True，重配APnc、AP50nc、AP75nc。

**判据**　若取消裁边或换互逆倍率后APnc差缩半支持对应混杂，面积分组不能由总APnc识别。

**记录**　互逆缩放并裁边，APnc 42.400，AP75nc 46.224。

## N17C　F08B F08A

[20261230T022842Z-839db3060598](../experiments/runs/20261230T022842Z-839db3060598/) · [completed](../experiments/runs/20261230T022842Z-839db3060598/end.json) · [计划](../experiments/runs/20261230T022842Z-839db3060598/plan.json) · [输入](../experiments/runs/20261230T022842Z-839db3060598/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022842Z-839db3060598/start.json) · [原始流](../experiments/runs/20261230T022842Z-839db3060598/streams/) · [输出](../experiments/runs/20261230T022842Z-839db3060598/outputs/) · [汇总](../experiments/runs/20261230T022842Z-839db3060598/outputs/summary.json) · [批注](../experiments/runs/20261230T022842Z-839db3060598/notes/20261230T024209Z-a1b99b2880f8.json)

上级 `—`。登记源码 `5a3a69c761d16e4fc571d627591a812ffd12d514`，仓库入口 [dev_more.py](../dev_more.py)。

D256。逐图固定中心缩放1.05，裁剪False，重配APnc、AP50nc、AP75nc。

**判据**　若取消裁边或换互逆倍率后APnc差缩半支持对应混杂，面积分组不能由总APnc识别。

**记录**　去裁边后扩1.05，APnc 42.868，AP75nc 47.022。扩缩差降至0.469点，缩半，局部支持裁边贡献。

## N17D　F08B F08A

[20261230T022848Z-c31a227a4093](../experiments/runs/20261230T022848Z-c31a227a4093/) · [completed](../experiments/runs/20261230T022848Z-c31a227a4093/end.json) · [计划](../experiments/runs/20261230T022848Z-c31a227a4093/plan.json) · [输入](../experiments/runs/20261230T022848Z-c31a227a4093/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022848Z-c31a227a4093/start.json) · [原始流](../experiments/runs/20261230T022848Z-c31a227a4093/streams/) · [输出](../experiments/runs/20261230T022848Z-c31a227a4093/outputs/) · [汇总](../experiments/runs/20261230T022848Z-c31a227a4093/outputs/summary.json) · [批注](../experiments/runs/20261230T022848Z-c31a227a4093/notes/20261230T024209Z-c858b76cdd1c.json)

上级 `—`。登记源码 `ac8ec83611640577d72776b19cf07ba721a01010`，仓库入口 [dev_more.py](../dev_more.py)。

D256。逐图固定中心缩放0.9523809523809523，裁剪False，重配APnc、AP50nc、AP75nc。

**判据**　若取消裁边或换互逆倍率后APnc差缩半支持对应混杂，面积分组不能由总APnc识别。

**记录**　互逆缩放无裁边，APnc 42.400，AP75nc 46.224，与裁边相同。

## N17E　F08B F08A

[20261230T022853Z-521e6c2290fa](../experiments/runs/20261230T022853Z-521e6c2290fa/) · [completed](../experiments/runs/20261230T022853Z-521e6c2290fa/end.json) · [计划](../experiments/runs/20261230T022853Z-521e6c2290fa/plan.json) · [输入](../experiments/runs/20261230T022853Z-521e6c2290fa/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022853Z-521e6c2290fa/start.json) · [原始流](../experiments/runs/20261230T022853Z-521e6c2290fa/streams/) · [输出](../experiments/runs/20261230T022853Z-521e6c2290fa/outputs/) · [汇总](../experiments/runs/20261230T022853Z-521e6c2290fa/outputs/summary.json) · [批注](../experiments/runs/20261230T022853Z-521e6c2290fa/notes/20261230T024209Z-063de3fabc75.json)

上级 `—`。登记源码 `2b9391d15bf163e6a98e9b31cd9a68203bc5b5be`，仓库入口 [dev_more.py](../dev_more.py)。

D256。逐图固定中心缩放0.95，裁剪True，重配APnc、AP50nc、AP75nc。

**判据**　若取消裁边或换互逆倍率后APnc差缩半支持对应混杂，面积分组不能由总APnc识别。

**记录**　原0.95并裁边，APnc 42.061，与扩框差1.425点。换互逆倍率未缩半，不能归因倍率不对称。

## N14　F45A F45B F31A

[20261230T022857Z-e5ad44cb56d3](../experiments/runs/20261230T022857Z-e5ad44cb56d3/) · [completed](../experiments/runs/20261230T022857Z-e5ad44cb56d3/end.json) · [计划](../experiments/runs/20261230T022857Z-e5ad44cb56d3/plan.json) · [输入](../experiments/runs/20261230T022857Z-e5ad44cb56d3/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T022857Z-e5ad44cb56d3/start.json) · [原始流](../experiments/runs/20261230T022857Z-e5ad44cb56d3/streams/) · [输出](../experiments/runs/20261230T022857Z-e5ad44cb56d3/outputs/) · [汇总](../experiments/runs/20261230T022857Z-e5ad44cb56d3/outputs/summary.json) · [批注](../experiments/runs/20261230T022857Z-e5ad44cb56d3/notes/20261230T024210Z-37440724352a.json)

上级 `—`。登记源码 `f71858fe72f7435c69c4986680d3c1ff656ddc6e`，仓库入口 [dev_more.py](../dev_more.py)。

D32。前8图拟合逐位置岭映射，后24图比较无编码器、线性、加全图均值、真实/错位C4及C5等范数增量。通道均池至256，C4横跨半序列循环错位。

**判据**　局部映射相对裸接命中差图重抽全正支持可部分挽回。C4严格命中同时胜错位和C5仅提示定位信息，不代替原头。

**记录**　D32前8图拟合、后24图测试。无编码器裸接8，逐点13，加均值10，完整140。逐点差区间−3至13。错位C4比真实C4更多命中，接口未修复，不能推原生融合。

## N18　F30A F30B

[20261230T023135Z-29b056b957db](../experiments/runs/20261230T023135Z-29b056b957db/) · [completed](../experiments/runs/20261230T023135Z-29b056b957db/end.json) · [计划](../experiments/runs/20261230T023135Z-29b056b957db/plan.json) · [输入](../experiments/runs/20261230T023135Z-29b056b957db/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T023135Z-29b056b957db/start.json) · [原始流](../experiments/runs/20261230T023135Z-29b056b957db/streams/) · [输出](../experiments/runs/20261230T023135Z-29b056b957db/outputs/) · [汇总](../experiments/runs/20261230T023135Z-29b056b957db/outputs/summary.json) · [批注](../experiments/runs/20261230T023135Z-29b056b957db/notes/20261230T024210Z-c35e066d9107.json)

上级 `—`。登记源码 `33ebbe8c5faab5b1ddc002631ef0c6066ccdc937`，仓库入口 [dev_more.py](../dev_more.py)。

D16。预解码，交替AB/BA，计变换、骨干含投影、编码器、解码器含头。固定密度窗与整图。

**判据**　两顺序编码时间比与平方和比秩相关均>0.3且编码中位比低于1支持趋势。无重复只作线索。

**记录**　D16预解码，裁窗路线相对整图的编码器耗时比中位0.891，平方和比0.531。两顺序秩相关0.209与0.546，未双过线。解码含头比2.57，不含NMS及选窗耗时，不能归因总延迟。

## N19　F35A F43B F31A F32B F45A F46B

[20261230T023403Z-2f1c06655d1f](../experiments/runs/20261230T023403Z-2f1c06655d1f/) · [failed](../experiments/runs/20261230T023403Z-2f1c06655d1f/end.json) · [计划](../experiments/runs/20261230T023403Z-2f1c06655d1f/plan.json) · [输入](../experiments/runs/20261230T023403Z-2f1c06655d1f/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T023403Z-2f1c06655d1f/start.json) · [原始流](../experiments/runs/20261230T023403Z-2f1c06655d1f/streams/) · [输出](../experiments/runs/20261230T023403Z-2f1c06655d1f/outputs/) · 排除 · [批注](../experiments/runs/20261230T023403Z-2f1c06655d1f/notes/20261230T024211Z-609106ac69e1.json)

上级 `20261229T030820Z-886c86a6ac33`。登记源码 `b6e430afdceffc53b3fac0e88e82d0e90d542e59`，仓库入口 [dev_cache.py](../dev_cache.py)。

T128 / P128。按原R50重建256张开发图缓存。与原逐图ID、逐槽标签、框及分数比对。

**判据**　标签全等、坐标差<0.1像素、分差<.001、P128零步AP误差<.001方能复用。

**记录**　单线程重建。零步P128 AP 41.018905，最大分差0.000039且类别全等，但最大坐标误差0.425像素超过0.1。失败，不采纳为训练输入，另用原双线程N19R。

## N20　F47A F47B Q10A Q10B

[20261230T023853Z-295f182cf4ed](../experiments/runs/20261230T023853Z-295f182cf4ed/) · [completed](../experiments/runs/20261230T023853Z-295f182cf4ed/end.json) · [计划](../experiments/runs/20261230T023853Z-295f182cf4ed/plan.json) · [输入](../experiments/runs/20261230T023853Z-295f182cf4ed/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T023853Z-295f182cf4ed/start.json) · [原始流](../experiments/runs/20261230T023853Z-295f182cf4ed/streams/) · [输出](../experiments/runs/20261230T023853Z-295f182cf4ed/outputs/) · [汇总](../experiments/runs/20261230T023853Z-295f182cf4ed/outputs/summary.json) · [批注](../experiments/runs/20261230T023853Z-295f182cf4ed/notes/20261230T024211Z-ee437f88af62.json)

上级 `20261229T032524Z-445091bfe815`。登记源码 `283e8cc2ab6ef3b79f6e14103db8fccee2d3176d`，仓库入口 [dev_dc.py](../dev_dc.py)。

T128 / P128。按原DC5 f0fb7ef5重建128张开发图教师特征。

**判据**　全体ID和形状一致，另复核基准训练臂。

**记录**　DC5原权重完整指纹匹配，128张训练图的ID、网格尺寸均复核。保留逐图缓存和哈希，尚需核验双处蒸馏端点。

## N19R　F35A F43B F31A F32B F45A F46B

[20261230T024213Z-de1daf4d6a9b](../experiments/runs/20261230T024213Z-de1daf4d6a9b/) · [completed](../experiments/runs/20261230T024213Z-de1daf4d6a9b/end.json) · [计划](../experiments/runs/20261230T024213Z-de1daf4d6a9b/plan.json) · [输入](../experiments/runs/20261230T024213Z-de1daf4d6a9b/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T024213Z-de1daf4d6a9b/start.json) · [原始流](../experiments/runs/20261230T024213Z-de1daf4d6a9b/streams/) · [输出](../experiments/runs/20261230T024213Z-de1daf4d6a9b/outputs/) · [汇总](../experiments/runs/20261230T024213Z-de1daf4d6a9b/outputs/summary.json) · [批注](../experiments/runs/20261230T024213Z-de1daf4d6a9b/notes/20261230T025922Z-e800d84ae66d.json)

上级 `20261230T023403Z-2f1c06655d1f`。登记源码 `355666ef53d6f47244d36bffcee92627f494d41a`，仓库入口 [dev_cache_retry.py](../dev_cache_retry.py)。

T128 / P128。按原R50重建256张开发图缓存。与原逐图ID、逐槽标签、框及分数比对。

**判据**　标签全等、坐标差<0.1像素、分差<.001、P128零步AP误差<.001方能复用。

**记录**　恢复原双线程后，T128与P128共256张末层100槽，分数、类别、四坐标六列的最大绝对差均为零。P128零步AP 41.018905、命中608。后续只接此缓存，不接失败的单线程版本。

## N27　F08B F16B F20A F21A F21B

[20261230T024548Z-5d588cad1295](../experiments/runs/20261230T024548Z-5d588cad1295/) · [completed](../experiments/runs/20261230T024548Z-5d588cad1295/end.json) · [计划](../experiments/runs/20261230T024548Z-5d588cad1295/plan.json) · [输入](../experiments/runs/20261230T024548Z-5d588cad1295/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T024548Z-5d588cad1295/start.json) · [原始流](../experiments/runs/20261230T024548Z-5d588cad1295/streams/) · [输出](../experiments/runs/20261230T024548Z-5d588cad1295/outputs/) · [汇总](../experiments/runs/20261230T024548Z-5d588cad1295/outputs/summary.json) · [批注](../experiments/runs/20261230T024548Z-5d588cad1295/notes/20261230T025923Z-075c600fee46.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `de5cbc8978d8fc15e8765a1792dbabf7d0e68876`，仓库入口 [dev_official.py](../dev_official.py)。

D256。仅提取D256普通与crowd框、面积及评价元数据并比对M09。

**判据**　原完整文件SHA与1861项普通标注逐项对齐才可用。

**记录**　原完整标注指纹全等。D256按白名单提取1861项普通目标与28项crowd，逐项核验普通目标ID、图号、类别和框。仅用于D256及其子集。

## N28　F49A

[20261230T024600Z-fab01b7b4e35](../experiments/runs/20261230T024600Z-fab01b7b4e35/) · [completed](../experiments/runs/20261230T024600Z-fab01b7b4e35/end.json) · [计划](../experiments/runs/20261230T024600Z-fab01b7b4e35/plan.json) · [输入](../experiments/runs/20261230T024600Z-fab01b7b4e35/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T024600Z-fab01b7b4e35/start.json) · [原始流](../experiments/runs/20261230T024600Z-fab01b7b4e35/streams/) · [输出](../experiments/runs/20261230T024600Z-fab01b7b4e35/outputs/) · [汇总](../experiments/runs/20261230T024600Z-fab01b7b4e35/outputs/summary.json) · [批注](../experiments/runs/20261230T024600Z-fab01b7b4e35/notes/20261230T025923Z-2cd0366ce45e.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `007d074cc81c6b6d6462c14bd62787edeffc3f3c`，仓库入口 [dev_official.py](../dev_official.py)。

D64。使用训练全量普通GT频次，按D256类别的中位频次定义低频，复核前100挤出。

**判据**　八项超过半数为低频且相对总体低频超额图重抽区间全正支持局部富集，反向削弱。

**记录**　按训练全量频次，原397命中中68项为低频，丢8项中2项为低频。1999次有损失的重抽，份额差区间−19.83至47.50个百分点，不能判定长尾集中。

## N29　F08A F08B

[20261230T024637Z-4b5060fd0dab](../experiments/runs/20261230T024637Z-4b5060fd0dab/) · [completed](../experiments/runs/20261230T024637Z-4b5060fd0dab/end.json) · [计划](../experiments/runs/20261230T024637Z-4b5060fd0dab/plan.json) · [输入](../experiments/runs/20261230T024637Z-4b5060fd0dab/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T024637Z-4b5060fd0dab/start.json) · [原始流](../experiments/runs/20261230T024637Z-4b5060fd0dab/streams/) · [输出](../experiments/runs/20261230T024637Z-4b5060fd0dab/outputs/) · [汇总](../experiments/runs/20261230T024637Z-4b5060fd0dab/outputs/summary.json) · [批注](../experiments/runs/20261230T024637Z-4b5060fd0dab/notes/20261230T025924Z-937c513e9636.json)

上级 `20261230T024548Z-5d588cad1295`。登记源码 `2a40df394cc5936a8c7ecac4e4a775c8a89295a3`，仓库入口 [dev_official.py](../dev_official.py)。

D256。先核对原扩缩AP。固定面积，用互逆倍率切换裁边，比较COCO AP、AP75、AP小。

**判据**　原AP误差<.001。无裁边的总AP差小于有裁边一半支持局部解释，仅小目标变化不能归因总AP。

**记录**　含crowd原AP复核扩框43.897、缩框42.470。固定面积，互逆倍率下有裁边43.897对42.811，取消裁边43.276对42.811，差从1.085降至0.465点。固定面积还会改变AP小，不能由此认定总体框偏大。

## N30　F16B

[20261230T024714Z-9b1349e29e4a](../experiments/runs/20261230T024714Z-9b1349e29e4a/) · [completed](../experiments/runs/20261230T024714Z-9b1349e29e4a/end.json) · [计划](../experiments/runs/20261230T024714Z-9b1349e29e4a/plan.json) · [输入](../experiments/runs/20261230T024714Z-9b1349e29e4a/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T024714Z-9b1349e29e4a/start.json) · [原始流](../experiments/runs/20261230T024714Z-9b1349e29e4a/streams/) · [输出](../experiments/runs/20261230T024714Z-9b1349e29e4a/outputs/) · [汇总](../experiments/runs/20261230T024714Z-9b1349e29e4a/outputs/summary.json) · [批注](../experiments/runs/20261230T024714Z-9b1349e29e4a/notes/20261230T025924Z-8fb2f9141df5.json)

上级 `20261230T024548Z-5d588cad1295`。登记源码 `bd9e0c1e072c8e0c7b8a3b1ba7dfe8e8b709b4eb`，仓库入口 [dev_official.py](../dev_official.py)。

D256。以COCO含crowd的原AP50贪心匹配为准，分别单删被抑制TP或其他、合删。

**判据**　基准及合删误差<.001，沿用M13双向0.2点且净差小于两种单删绝对值才支持大幅抵消。

**记录**　含crowd AP50基准66.141。单删被抑制TP为65.975，单删其余为66.782，合删为66.663。TP降0.166，合删净增0.521，不符大幅抵消。

## N31　F20A F20B F21A F21B

[20261230T024742Z-383dfccf9bf0](../experiments/runs/20261230T024742Z-383dfccf9bf0/) · [failed](../experiments/runs/20261230T024742Z-383dfccf9bf0/end.json) · [计划](../experiments/runs/20261230T024742Z-383dfccf9bf0/plan.json) · [输入](../experiments/runs/20261230T024742Z-383dfccf9bf0/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T024742Z-383dfccf9bf0/start.json) · [原始流](../experiments/runs/20261230T024742Z-383dfccf9bf0/streams/) · [输出](../experiments/runs/20261230T024742Z-383dfccf9bf0/outputs/) · 排除 · [批注](../experiments/runs/20261230T024742Z-383dfccf9bf0/notes/20261230T025925Z-52996999cf61.json)

上级 `20261230T024548Z-5d588cad1295`。登记源码 `ffe18b80194e9526d828cc09e469360c7ed3ca74`，仓库入口 [dev_official.py](../dev_official.py)。

D64。四格COCO含crowd AP逐图共用5000次重抽，按阈值处理忽略项；相同检测副本并列。

**判据**　单次全权重需复核到1e-6点，跨零未决。与原覆盖同向才支持覆盖机制，不能按三次重抽选区间。

**记录**　首臂完成COCO评估后，重抽索引字典引用未定义变量i，未得到交互。首试排除，N31R改用原图ID。

## N33　F15A F15B

[20261230T024753Z-32eee9fe682e](../experiments/runs/20261230T024753Z-32eee9fe682e/) · [completed](../experiments/runs/20261230T024753Z-32eee9fe682e/end.json) · [计划](../experiments/runs/20261230T024753Z-32eee9fe682e/plan.json) · [输入](../experiments/runs/20261230T024753Z-32eee9fe682e/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T024753Z-32eee9fe682e/start.json) · [原始流](../experiments/runs/20261230T024753Z-32eee9fe682e/streams/) · [输出](../experiments/runs/20261230T024753Z-32eee9fe682e/outputs/) · [汇总](../experiments/runs/20261230T024753Z-32eee9fe682e/outputs/summary.json) · [批注](../experiments/runs/20261230T024753Z-32eee9fe682e/notes/20261230T025925Z-04d078b01fb9.json)

上级 `20261230T024548Z-5d588cad1295`。登记源码 `0411be048c8240d854fe86fa2b4e204c34845dd4`，仓库入口 [dev_official.py](../dev_official.py)。

P128 D256。冻结原P128误报阈值，在D256按原标签逻辑排除crowd，按0–3、4–9、10+双向标准化并独立按图重抽2000次。

**判据**　两个标准化差区间全正支持组内尾部；均比原始差收缩过半且同方向支持构成。开发域不能外推留出。

**记录**　冻结0.937510848门槛。P128误报64，D256误报179。每图差0.199，两种标准化后0.158与0.178，区间−0.013至0.344和−0.007至0.361。既未缩半也未双过零，不能推至留出集。

## N32　Q14A Q14B

[20261230T024804Z-b1268ceb857b](../experiments/runs/20261230T024804Z-b1268ceb857b/) · [interrupted](../experiments/runs/20261230T024804Z-b1268ceb857b/end.json) · [计划](../experiments/runs/20261230T024804Z-b1268ceb857b/plan.json) · [输入](../experiments/runs/20261230T024804Z-b1268ceb857b/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T024804Z-b1268ceb857b/start.json) · [原始流](../experiments/runs/20261230T024804Z-b1268ceb857b/streams/) · [输出](../experiments/runs/20261230T024804Z-b1268ceb857b/outputs/) · 排除 · [批注](../experiments/runs/20261230T024804Z-b1268ceb857b/notes/20261230T025926Z-d546949a9a94.json)

上级 `20261229T232835Z-19c96a3878cf`。登记源码 `910327c04140f5e3c64b2d20be43004f2f1bb7d6`，仓库入口 [dev_official.py](../dev_official.py)。

D32。在原分辨率和同一网格上，用规范化零遮窗外。预选完全包含普通目标最多的5/9角窗，仅计内部目标两档同类覆盖。

**判据**　两个重抽区间全正支持独立收益，均负削弱。特权选择只是上界探针，不能复现真实窗口。

**记录**　单线程整图及遮窗逐图复算，触发180秒上限，信号14。未算完整终点，保留部分输出。关联重试N32R改用已核验整图预测并复查前两图。

## N31R　F20A F20B F21A F21B

[20261230T025117Z-e9d402a047b3](../experiments/runs/20261230T025117Z-e9d402a047b3/) · [completed](../experiments/runs/20261230T025117Z-e9d402a047b3/end.json) · [计划](../experiments/runs/20261230T025117Z-e9d402a047b3/plan.json) · [输入](../experiments/runs/20261230T025117Z-e9d402a047b3/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025117Z-e9d402a047b3/start.json) · [原始流](../experiments/runs/20261230T025117Z-e9d402a047b3/streams/) · [输出](../experiments/runs/20261230T025117Z-e9d402a047b3/outputs/) · [汇总](../experiments/runs/20261230T025117Z-e9d402a047b3/outputs/summary.json) · [批注](../experiments/runs/20261230T025117Z-e9d402a047b3/notes/20261230T025926Z-7b51c7598b46.json)

上级 `20261230T024742Z-383dfccf9bf0`。登记源码 `f2b4611789dcc2fe9fcc5fbab8c5a9e878506beb`，仓库入口 [dev_official.py](../dev_official.py)。

D64。四格COCO含crowd AP逐图共用5000次重抽，按阈值处理忽略项；相同检测副本并列。

**判据**　单次全权重需复核到1e-6点，跨零未决。与原覆盖同向才支持覆盖机制，不能按三次重抽选区间。

**记录**　含crowd四格AP按分数固定、调配及去重固定、调配顺序为51.146、50.351、51.227、52.262。交互+1.830，5000次按图重抽区间−0.035至3.571，143次非正。分数调配AP50只降0.014，AP75降1.137。不能认为交互稳定。

## N32R　Q14A Q14B

[20261230T025146Z-33c1d0f61bbb](../experiments/runs/20261230T025146Z-33c1d0f61bbb/) · [completed](../experiments/runs/20261230T025146Z-33c1d0f61bbb/end.json) · [计划](../experiments/runs/20261230T025146Z-33c1d0f61bbb/plan.json) · [输入](../experiments/runs/20261230T025146Z-33c1d0f61bbb/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025146Z-33c1d0f61bbb/start.json) · [原始流](../experiments/runs/20261230T025146Z-33c1d0f61bbb/streams/) · [输出](../experiments/runs/20261230T025146Z-33c1d0f61bbb/outputs/) · [汇总](../experiments/runs/20261230T025146Z-33c1d0f61bbb/outputs/summary.json) · [批注](../experiments/runs/20261230T025146Z-33c1d0f61bbb/notes/20261230T025927Z-dd5c377194ec.json)

上级 `20261230T024804Z-b1268ceb857b`。登记源码 `730c8c9fe50c7352d95983d1a4b1eae6d0e122fd`，仓库入口 [dev_official.py](../dev_official.py)。

D32。在原分辨率和同一网格上，用规范化零遮窗外。预选完全包含普通目标最多的5/9角窗，仅计内部目标两档同类覆盖。

**判据**　两个重抽区间全正支持独立收益，均负削弱。特权选择只是上界探针，不能复现真实窗口。

**记录**　D32原像素角窗内90个目标，遮窗外前后同类命中70→53、严格39→16。图重抽净差−36至−3与−40至−9。遮挡造成边界伪影，不能等同真实裁窗或推断尺度主因。

## N23k142　F43A F43B

[20261230T025353Z-6ecdc7d847e7](../experiments/runs/20261230T025353Z-6ecdc7d847e7/) · [completed](../experiments/runs/20261230T025353Z-6ecdc7d847e7/end.json) · [计划](../experiments/runs/20261230T025353Z-6ecdc7d847e7/plan.json) · [输入](../experiments/runs/20261230T025353Z-6ecdc7d847e7/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025353Z-6ecdc7d847e7/start.json) · [原始流](../experiments/runs/20261230T025353Z-6ecdc7d847e7/streams/) · [输出](../experiments/runs/20261230T025353Z-6ecdc7d847e7/outputs/) · [汇总](../experiments/runs/20261230T025353Z-6ecdc7d847e7/outputs/summary.json) · [批注](../experiments/runs/20261230T025353Z-6ecdc7d847e7/notes/20261230T025927Z-214ef74e4cd8.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `681ab439dede38eb0678d493cd35539c80fedca3`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320动态重配，固定每图删除数换随机种子。soft不删框，对同图正项按存留比例降权，保留原分母。

**判据**　基准误差<.001点。三名单出现符号反转只支持名单敏感，平均AP大于0.5或小目标大于1才算实用。

**记录**　原k1基线复现，AP 42.25473，AP小9.79571，613个命中。88为名义对照数，实际未删。

## N24orig　F35A F35B

[20261230T025414Z-3380cc957df0](../experiments/runs/20261230T025414Z-3380cc957df0/) · [completed](../experiments/runs/20261230T025414Z-3380cc957df0/end.json) · [计划](../experiments/runs/20261230T025414Z-3380cc957df0/plan.json) · [输入](../experiments/runs/20261230T025414Z-3380cc957df0/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025414Z-3380cc957df0/start.json) · [原始流](../experiments/runs/20261230T025414Z-3380cc957df0/streams/) · [输出](../experiments/runs/20261230T025414Z-3380cc957df0/outputs/) · [汇总](../experiments/runs/20261230T025414Z-3380cc957df0/outputs/summary.json) · [批注](../experiments/runs/20261230T025414Z-3380cc957df0/notes/20261230T025928Z-4c403815ecdf.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `066a2a5a1bcc43090e172044c1d8a28bdaafac96`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320，动态指派后拒绝IoU<.3，base保留，orig原改背景，ignore与background均锁原分母，denom仅在忽略时重算分母。

**判据**　原改背景端点误差<.001点。锁分母忽略与背景AP小差小于0.05且两者均降超0.05支持移除。忽略高出0.05支持额外压制。

**记录**　原拒配131个，AP 42.48327，AP小9.73283，命中612，原端点复核通过，需结合固定分母分解。

## N21　F37A

[20261230T025436Z-7045d3217fc0](../experiments/runs/20261230T025436Z-7045d3217fc0/) · [completed](../experiments/runs/20261230T025436Z-7045d3217fc0/end.json) · [计划](../experiments/runs/20261230T025436Z-7045d3217fc0/plan.json) · [输入](../experiments/runs/20261230T025436Z-7045d3217fc0/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025436Z-7045d3217fc0/start.json) · [原始流](../experiments/runs/20261230T025436Z-7045d3217fc0/streams/) · [输出](../experiments/runs/20261230T025436Z-7045d3217fc0/outputs/) · [汇总](../experiments/runs/20261230T025436Z-7045d3217fc0/outputs/summary.json) · [批注](../experiments/runs/20261230T025436Z-7045d3217fc0/notes/20261230T025928Z-23584daa8d8b.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `59f84bb4d333483e0a5f4e09911421d4be531d2e`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。320整分类头梯度，T128排除前32图，最接近平局改配按每项差≤.13517，P128独立梯度。

**判据**　至少20个有效批次，重抽余弦差全正支持，全负削弱。不同于原800。

**记录**　320整分类头排除前32图，20批有改配。相对探针的余弦差均值−0.00830，重抽区间−0.0283至0.0083。与原800不同，不能确认改善。

## N22　F46B Q27A

[20261230T025453Z-0832a7474fac](../experiments/runs/20261230T025453Z-0832a7474fac/) · [completed](../experiments/runs/20261230T025453Z-0832a7474fac/end.json) · [计划](../experiments/runs/20261230T025453Z-0832a7474fac/plan.json) · [输入](../experiments/runs/20261230T025453Z-0832a7474fac/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025453Z-0832a7474fac/start.json) · [原始流](../experiments/runs/20261230T025453Z-0832a7474fac/streams/) · [输出](../experiments/runs/20261230T025453Z-0832a7474fac/outputs/) · [汇总](../experiments/runs/20261230T025453Z-0832a7474fac/outputs/summary.json) · [批注](../experiments/runs/20261230T025453Z-0832a7474fac/notes/20261230T025928Z-3d565f348256.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `813be90ae2a16e0a5e79d0f468e343ded70ffeef`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。重建优选和三套等额随机的实际第三层指派，逐批同一步长.003测L1独立和共享方向。

**判据**　须逐步核验末层指派及478项。独立差全负且共享差跨零支持单步抵消，均负削弱完全抵消。

**记录**　锁原四条轨迹逐步末层指派，每臂478项。优选减三套等额随机的每批L1变化，独立区间−0.00402至−0.00265，共享−0.00134至−0.00020。存在衰减，但未完全抵消。单步、批内合方向，不能推出多步AP。

## N23ignore137　F43A F43B

[20261230T025513Z-01a0774ccd81](../experiments/runs/20261230T025513Z-01a0774ccd81/) · [completed](../experiments/runs/20261230T025513Z-01a0774ccd81/end.json) · [计划](../experiments/runs/20261230T025513Z-01a0774ccd81/plan.json) · [输入](../experiments/runs/20261230T025513Z-01a0774ccd81/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025513Z-01a0774ccd81/start.json) · [原始流](../experiments/runs/20261230T025513Z-01a0774ccd81/streams/) · [输出](../experiments/runs/20261230T025513Z-01a0774ccd81/outputs/) · [汇总](../experiments/runs/20261230T025513Z-01a0774ccd81/outputs/summary.json) · [批注](../experiments/runs/20261230T025513Z-01a0774ccd81/notes/20261230T025929Z-4f5623e75764.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `d706e6ffa34708f2cfda6f8880d6cdfa581d980c`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320动态重配，固定每图删除数换随机种子。soft不删框，对同图正项按存留比例降权，保留原分母。

**判据**　基准误差<.001点。三名单出现符号反转只支持名单敏感，平均AP大于0.5或小目标大于1才算实用。

**记录**　原320忽略，137名单隐88，AP 42.37142，AP小9.71605。比基准略升，未达实用线。

## N23missing137　F43A F43B

[20261230T025535Z-48a32585e76d](../experiments/runs/20261230T025535Z-48a32585e76d/) · [completed](../experiments/runs/20261230T025535Z-48a32585e76d/end.json) · [计划](../experiments/runs/20261230T025535Z-48a32585e76d/plan.json) · [输入](../experiments/runs/20261230T025535Z-48a32585e76d/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025535Z-48a32585e76d/start.json) · [原始流](../experiments/runs/20261230T025535Z-48a32585e76d/streams/) · [输出](../experiments/runs/20261230T025535Z-48a32585e76d/outputs/) · [汇总](../experiments/runs/20261230T025535Z-48a32585e76d/outputs/summary.json) · [批注](../experiments/runs/20261230T025535Z-48a32585e76d/notes/20261230T025929Z-44b14a7c3d82.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `831d5af3ec627c108a3af4219143cb1fdaf25a30`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320动态重配，固定每图删除数换随机种子。soft不删框，对同图正项按存留比例降权，保留原分母。

**判据**　基准误差<.001点。三名单出现符号反转只支持名单敏感，平均AP大于0.5或小目标大于1才算实用。

**记录**　原320背景，137名单隐88，AP 42.37268，AP小9.71599。同名单两处理AP差约0.0013。

## N23ignore2027　F43A F43B

[20261230T025554Z-6896461a9e57](../experiments/runs/20261230T025554Z-6896461a9e57/) · [completed](../experiments/runs/20261230T025554Z-6896461a9e57/end.json) · [计划](../experiments/runs/20261230T025554Z-6896461a9e57/plan.json) · [输入](../experiments/runs/20261230T025554Z-6896461a9e57/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025554Z-6896461a9e57/start.json) · [原始流](../experiments/runs/20261230T025554Z-6896461a9e57/streams/) · [输出](../experiments/runs/20261230T025554Z-6896461a9e57/outputs/) · [汇总](../experiments/runs/20261230T025554Z-6896461a9e57/outputs/summary.json) · [批注](../experiments/runs/20261230T025554Z-6896461a9e57/notes/20261230T025930Z-815ce788642e.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `7f67c8a0c0ca05345f724125c30170f6082f5790`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320动态重配，固定每图删除数换随机种子。soft不删框，对同图正项按存留比例降权，保留原分母。

**判据**　基准误差<.001点。三名单出现符号反转只支持名单敏感，平均AP大于0.5或小目标大于1才算实用。

**记录**　原320忽略，2027名单隐88，AP 42.34006，AP小9.63753。未复现800固定指派的变号。

## N23missing2027　F43A F43B

[20261230T025613Z-e6697d0781b4](../experiments/runs/20261230T025613Z-e6697d0781b4/) · [completed](../experiments/runs/20261230T025613Z-e6697d0781b4/end.json) · [计划](../experiments/runs/20261230T025613Z-e6697d0781b4/plan.json) · [输入](../experiments/runs/20261230T025613Z-e6697d0781b4/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025613Z-e6697d0781b4/start.json) · [原始流](../experiments/runs/20261230T025613Z-e6697d0781b4/streams/) · [输出](../experiments/runs/20261230T025613Z-e6697d0781b4/outputs/) · [汇总](../experiments/runs/20261230T025613Z-e6697d0781b4/outputs/summary.json) · [批注](../experiments/runs/20261230T025613Z-e6697d0781b4/notes/20261230T025930Z-72343f2dcd7f.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `232a354e9910db16b80d47e5d3c664552aec6be9`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320动态重配，固定每图删除数换随机种子。soft不删框，对同图正项按存留比例降权，保留原分母。

**判据**　基准误差<.001点。三名单出现符号反转只支持名单敏感，平均AP大于0.5或小目标大于1才算实用。

**记录**　原320背景，2027名单隐88，AP 42.34112，AP小9.63713。三份名单相对基准均正，幅度小。

## N23soft42　F43A F43B

[20261230T025632Z-bff906b562ab](../experiments/runs/20261230T025632Z-bff906b562ab/) · [completed](../experiments/runs/20261230T025632Z-bff906b562ab/end.json) · [计划](../experiments/runs/20261230T025632Z-bff906b562ab/plan.json) · [输入](../experiments/runs/20261230T025632Z-bff906b562ab/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025632Z-bff906b562ab/start.json) · [原始流](../experiments/runs/20261230T025632Z-bff906b562ab/streams/) · [输出](../experiments/runs/20261230T025632Z-bff906b562ab/outputs/) · [汇总](../experiments/runs/20261230T025632Z-bff906b562ab/outputs/summary.json) · [批注](../experiments/runs/20261230T025632Z-bff906b562ab/notes/20261230T025930Z-3e9e6315c017.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `c7214931ce88db3ba69173dd686ee6b41368e81d`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320动态重配，固定每图删除数换随机种子。soft不删框，对同图正项按存留比例降权，保留原分母。

**判据**　基准误差<.001点。三名单出现符号反转只支持名单敏感，平均AP大于0.5或小目标大于1才算实用。

**记录**　原320不删标注，均摊88项正质量降权。AP 42.35156，较基准+0.09683点。AP小9.67307，低于基准。支持轻微总体方向，不代表可部署收益。

## N24base　F35A F35B

[20261230T025652Z-c15ac490d458](../experiments/runs/20261230T025652Z-c15ac490d458/) · [completed](../experiments/runs/20261230T025652Z-c15ac490d458/end.json) · [计划](../experiments/runs/20261230T025652Z-c15ac490d458/plan.json) · [输入](../experiments/runs/20261230T025652Z-c15ac490d458/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025652Z-c15ac490d458/start.json) · [原始流](../experiments/runs/20261230T025652Z-c15ac490d458/streams/) · [输出](../experiments/runs/20261230T025652Z-c15ac490d458/outputs/) · [汇总](../experiments/runs/20261230T025652Z-c15ac490d458/outputs/summary.json) · [批注](../experiments/runs/20261230T025652Z-c15ac490d458/notes/20261230T025930Z-81e2bc4d686f.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `28f5b8a26372ce5422a87578bac42c654416fa76`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320，动态指派后拒绝IoU<.3，base保留，orig原改背景，ignore与background均锁原分母，denom仅在忽略时重算分母。

**判据**　原改背景端点误差<.001点。锁分母忽略与背景AP小差小于0.05且两者均降超0.05支持移除。忽略高出0.05支持额外压制。

**记录**　保留所有项，AP 42.25473，AP小9.79571，613个命中。与原始k1端点相同。

## N24ignore　F35A F35B

[20261230T025712Z-bdce3c7a4fcb](../experiments/runs/20261230T025712Z-bdce3c7a4fcb/) · [completed](../experiments/runs/20261230T025712Z-bdce3c7a4fcb/end.json) · [计划](../experiments/runs/20261230T025712Z-bdce3c7a4fcb/plan.json) · [输入](../experiments/runs/20261230T025712Z-bdce3c7a4fcb/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025712Z-bdce3c7a4fcb/start.json) · [原始流](../experiments/runs/20261230T025712Z-bdce3c7a4fcb/streams/) · [输出](../experiments/runs/20261230T025712Z-bdce3c7a4fcb/outputs/) · [汇总](../experiments/runs/20261230T025712Z-bdce3c7a4fcb/outputs/summary.json) · [批注](../experiments/runs/20261230T025712Z-bdce3c7a4fcb/notes/20261230T025931Z-a5cadf0aadcc.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `317355ef86e65a06f391beef96564beb0e8aae81`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320，动态指派后拒绝IoU<.3，base保留，orig原改背景，ignore与background均锁原分母，denom仅在忽略时重算分母。

**判据**　原改背景端点误差<.001点。锁分母忽略与背景AP小差小于0.05且两者均降超0.05支持移除。忽略高出0.05支持额外压制。

**记录**　固定原分母，只忽略，动态拒配132项。AP 42.25831，AP小9.71837，较保留小目标降0.07734点。

## N24background　F35A F35B

[20261230T025732Z-cbe228d4973f](../experiments/runs/20261230T025732Z-cbe228d4973f/) · [completed](../experiments/runs/20261230T025732Z-cbe228d4973f/end.json) · [计划](../experiments/runs/20261230T025732Z-cbe228d4973f/plan.json) · [输入](../experiments/runs/20261230T025732Z-cbe228d4973f/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025732Z-cbe228d4973f/start.json) · [原始流](../experiments/runs/20261230T025732Z-cbe228d4973f/streams/) · [输出](../experiments/runs/20261230T025732Z-cbe228d4973f/outputs/) · [汇总](../experiments/runs/20261230T025732Z-cbe228d4973f/outputs/summary.json) · [批注](../experiments/runs/20261230T025732Z-cbe228d4973f/notes/20261230T025931Z-2d8eb03ce8a0.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `99eb9accc4d2598fb2c844bf49f6f0fb3181aeac`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320，动态指派后拒绝IoU<.3，base保留，orig原改背景，ignore与background均锁原分母，denom仅在忽略时重算分母。

**判据**　原改背景端点误差<.001点。锁分母忽略与背景AP小差小于0.05且两者均降超0.05支持移除。忽略高出0.05支持额外压制。

**记录**　固定原分母，改背景，动态拒配132项。AP 42.25831，AP小9.71837。与忽略端点相同，不据此断言网络状态相同。

## N24denom　F35A F35B

[20261230T025750Z-36a3c21070fa](../experiments/runs/20261230T025750Z-36a3c21070fa/) · [completed](../experiments/runs/20261230T025750Z-36a3c21070fa/end.json) · [计划](../experiments/runs/20261230T025750Z-36a3c21070fa/plan.json) · [输入](../experiments/runs/20261230T025750Z-36a3c21070fa/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025750Z-36a3c21070fa/start.json) · [原始流](../experiments/runs/20261230T025750Z-36a3c21070fa/streams/) · [输出](../experiments/runs/20261230T025750Z-36a3c21070fa/outputs/) · [汇总](../experiments/runs/20261230T025750Z-36a3c21070fa/outputs/summary.json) · [批注](../experiments/runs/20261230T025750Z-36a3c21070fa/notes/20261230T025932Z-012d49c2637f.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `5dde9e22516c5f38e9346689476d7a77176476dc`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320，动态指派后拒绝IoU<.3，base保留，orig原改背景，ignore与background均锁原分母，denom仅在忽略时重算分母。

**判据**　原改背景端点误差<.001点。锁分母忽略与背景AP小差小于0.05且两者均降超0.05支持移除。忽略高出0.05支持额外压制。

**记录**　忽略并重算分母，拒配131项，AP 42.48327，AP小9.73283。与原改背景极接近，锁分母和改分母轨迹不能混为一臂。

## N25adapt　F45A F45B

[20261230T025810Z-7c0b1f6f298e](../experiments/runs/20261230T025810Z-7c0b1f6f298e/) · [completed](../experiments/runs/20261230T025810Z-7c0b1f6f298e/end.json) · [计划](../experiments/runs/20261230T025810Z-7c0b1f6f298e/plan.json) · [输入](../experiments/runs/20261230T025810Z-7c0b1f6f298e/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025810Z-7c0b1f6f298e/start.json) · [原始流](../experiments/runs/20261230T025810Z-7c0b1f6f298e/streams/) · [输出](../experiments/runs/20261230T025810Z-7c0b1f6f298e/outputs/) · [汇总](../experiments/runs/20261230T025810Z-7c0b1f6f298e/outputs/summary.json) · [批注](../experiments/runs/20261230T025810Z-7c0b1f6f298e/notes/20261230T025933Z-9a5678974b15.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `f42558b7fdeda399a570de666b0b2422ec8320d0`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320固定融合分支等输入范数5%，真C4、半序列错位、同C5。门控用局部或附加图均值输入，弱起点保留零初始化。无编码器用逐点或叠加均值岭映射。

**判据**　严格AP和AP小均高于两对照才支持C4定位。局部门控图内标准差仍<.001而上下文>.005才支持输入不足。逐点适配使P32较裸接净增至少20个命中支持部分恢复。

**记录**　用T128拟合逐点线性映射。P32裸接7个命中，适配后34个，AP 2.477。多27个通过预设线，远低于完整177，不能声称恢复了全部上下文。

## N25adaptMean　F45A F45B

[20261230T025837Z-f359d7773375](../experiments/runs/20261230T025837Z-f359d7773375/) · [completed](../experiments/runs/20261230T025837Z-f359d7773375/end.json) · [计划](../experiments/runs/20261230T025837Z-f359d7773375/plan.json) · [输入](../experiments/runs/20261230T025837Z-f359d7773375/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025837Z-f359d7773375/start.json) · [原始流](../experiments/runs/20261230T025837Z-f359d7773375/streams/) · [输出](../experiments/runs/20261230T025837Z-f359d7773375/outputs/) · [汇总](../experiments/runs/20261230T025837Z-f359d7773375/outputs/summary.json) · [批注](../experiments/runs/20261230T025837Z-f359d7773375/notes/20261230T025933Z-e30967befe89.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `f3e2bc19474828ebd3887b7614a04a2cd4fce01c`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320固定融合分支等输入范数5%，真C4、半序列错位、同C5。门控用局部或附加图均值输入，弱起点保留零初始化。无编码器用逐点或叠加均值岭映射。

**判据**　严格AP和AP小均高于两对照才支持C4定位。局部门控图内标准差仍<.001而上下文>.005才支持输入不足。逐点适配使P32较裸接净增至少20个命中支持部分恢复。

**记录**　T128线性适配加图均值，P32为40个命中，AP 2.536。略高于逐点34个，仍不能说明完整上下文可替代。

## N26both　F47A F47B Q10A Q10B

[20261230T025900Z-206a3bac8884](../experiments/runs/20261230T025900Z-206a3bac8884/) · [registration_error](../experiments/runs/20261230T025900Z-206a3bac8884/end.json) · [计划](../experiments/runs/20261230T025900Z-206a3bac8884/plan.json) · 未生成 · [启动与环境](../experiments/runs/20261230T025900Z-206a3bac8884/start.json) · 未生成 · 未生成 · 排除 · [批注](../experiments/runs/20261230T025900Z-206a3bac8884/notes/20261230T025934Z-e2d574227df5.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `f520e4557494bab480c8406f39c0f0911d6a5a4d`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320两处辅助梯度求和作基准，单位置臂逐图将辅助梯度范数配到同状态双处。

**判据**　双处原AP误差<.001。等范数单处若仍均落后双处0.1点以上削弱单纯规模解释，否则保持未决。

**记录**　登记已推送到f924f0f，核对远端时HTTP 503。记录器在启动子进程前停止，无原始实验流、输入实测或结果。保留recorder-error，关联N26bothR。

## N26bothR　F47A F47B Q10A Q10B

[20261230T025937Z-67df96a2988e](../experiments/runs/20261230T025937Z-67df96a2988e/) · [completed](../experiments/runs/20261230T025937Z-67df96a2988e/end.json) · [计划](../experiments/runs/20261230T025937Z-67df96a2988e/plan.json) · [输入](../experiments/runs/20261230T025937Z-67df96a2988e/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T025937Z-67df96a2988e/start.json) · [原始流](../experiments/runs/20261230T025937Z-67df96a2988e/streams/) · [输出](../experiments/runs/20261230T025937Z-67df96a2988e/outputs/) · [汇总](../experiments/runs/20261230T025937Z-67df96a2988e/outputs/summary.json) · [批注](../experiments/runs/20261230T025937Z-67df96a2988e/notes/20261230T071857Z-8bb599b98f5b.json)

上级 `20261230T025900Z-206a3bac8884`。登记源码 `cf5c34f9b80a071f2263b08b751f6ac583505c07`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320两处辅助梯度求和作基准，单位置臂逐图将辅助梯度范数配到同状态双处。

**判据**　双处原AP误差<.001。等范数单处若仍均落后双处0.1点以上削弱单纯规模解释，否则保持未决。

**记录**　双处基准重试，AP 42.38313，AP小9.70952，命中613，复现原端点。逐图辅助范数作为同状态单臂参照。

## N26neck　F47A F47B Q10A Q10B

[20261230T030125Z-e6791caad89b](../experiments/runs/20261230T030125Z-e6791caad89b/) · [completed](../experiments/runs/20261230T030125Z-e6791caad89b/end.json) · [计划](../experiments/runs/20261230T030125Z-e6791caad89b/plan.json) · [输入](../experiments/runs/20261230T030125Z-e6791caad89b/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T030125Z-e6791caad89b/start.json) · [原始流](../experiments/runs/20261230T030125Z-e6791caad89b/streams/) · [输出](../experiments/runs/20261230T030125Z-e6791caad89b/outputs/) · [汇总](../experiments/runs/20261230T030125Z-e6791caad89b/outputs/summary.json) · [批注](../experiments/runs/20261230T030125Z-e6791caad89b/notes/20261230T071857Z-42c81dc9b1fc.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `4a427bc2a350203efcb0b817eb968a94e1348c15`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320两处辅助梯度求和作基准，单位置臂逐图将辅助梯度范数配到同状态双处。

**判据**　双处原AP误差<.001。等范数单处若仍均落后双处0.1点以上削弱单纯规模解释，否则保持未决。

**记录**　仅颈部辅助范数配到本状态双处，AP 42.23571，AP小9.75395，总体低0.14742点。仍需另一单臂。

## N26encoder　F47A F47B Q10A Q10B

[20261230T030251Z-44ae09cd7d8b](../experiments/runs/20261230T030251Z-44ae09cd7d8b/) · [completed](../experiments/runs/20261230T030251Z-44ae09cd7d8b/end.json) · [计划](../experiments/runs/20261230T030251Z-44ae09cd7d8b/plan.json) · [输入](../experiments/runs/20261230T030251Z-44ae09cd7d8b/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T030251Z-44ae09cd7d8b/start.json) · [原始流](../experiments/runs/20261230T030251Z-44ae09cd7d8b/streams/) · [输出](../experiments/runs/20261230T030251Z-44ae09cd7d8b/outputs/) · [汇总](../experiments/runs/20261230T030251Z-44ae09cd7d8b/outputs/summary.json) · [批注](../experiments/runs/20261230T030251Z-44ae09cd7d8b/notes/20261230T071857Z-ffb63cc2538e.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `9aec90bff5244afb0bf1e3428ae089083e33fc8c`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320两处辅助梯度求和作基准，单位置臂逐图将辅助梯度范数配到同状态双处。

**判据**　双处原AP误差<.001。等范数单处若仍均落后双处0.1点以上削弱单纯规模解释，否则保持未决。

**记录**　仅编码器辅助范数配到本状态双处，AP 42.25906，AP小9.69508，比双处低0.12407点。两单臂均落后超过0.1点，削弱只看辅助范数的解释。仅单种子，未配平最终合梯度或跨种子方差。

## N25aligned　F31A

[20261230T030438Z-a6000cc2a0f5](../experiments/runs/20261230T030438Z-a6000cc2a0f5/) · [completed](../experiments/runs/20261230T030438Z-a6000cc2a0f5/end.json) · [计划](../experiments/runs/20261230T030438Z-a6000cc2a0f5/plan.json) · [输入](../experiments/runs/20261230T030438Z-a6000cc2a0f5/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T030438Z-a6000cc2a0f5/start.json) · [原始流](../experiments/runs/20261230T030438Z-a6000cc2a0f5/streams/) · [输出](../experiments/runs/20261230T030438Z-a6000cc2a0f5/outputs/) · [汇总](../experiments/runs/20261230T030438Z-a6000cc2a0f5/outputs/summary.json) · [批注](../experiments/runs/20261230T030438Z-a6000cc2a0f5/notes/20261230T071858Z-69b29a22392d.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `6cb8bc59b6d56bec7f07007355e2e559ca7ff316`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320固定融合分支等输入范数5%，真C4、半序列错位、同C5。门控用局部或附加图均值输入，弱起点保留零初始化。无编码器用逐点或叠加均值岭映射。

**判据**　严格AP和AP小均高于两对照才支持C4定位。局部门控图内标准差仍<.001而上下文>.005才支持输入不足。逐点适配使P32较裸接净增至少20个命中支持部分恢复。

**记录**　原320等5%增量，真C4对齐支路AP 42.47077，AP75 45.63574，AP小9.51183。需同时与错位C4及等宽C5比较。

## N25shift　F31A

[20261230T030613Z-eaa4e8231d1f](../experiments/runs/20261230T030613Z-eaa4e8231d1f/) · [completed](../experiments/runs/20261230T030613Z-eaa4e8231d1f/end.json) · [计划](../experiments/runs/20261230T030613Z-eaa4e8231d1f/plan.json) · [输入](../experiments/runs/20261230T030613Z-eaa4e8231d1f/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T030613Z-eaa4e8231d1f/start.json) · [原始流](../experiments/runs/20261230T030613Z-eaa4e8231d1f/streams/) · [输出](../experiments/runs/20261230T030613Z-eaa4e8231d1f/outputs/) · [汇总](../experiments/runs/20261230T030613Z-eaa4e8231d1f/outputs/summary.json) · [批注](../experiments/runs/20261230T030613Z-eaa4e8231d1f/notes/20261230T071858Z-883947342829.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `cb7cc7b305af59c3760f90db6fe65f977e6eb309`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320固定融合分支等输入范数5%，真C4、半序列错位、同C5。门控用局部或附加图均值输入，弱起点保留零初始化。无编码器用逐点或叠加均值岭映射。

**判据**　严格AP和AP小均高于两对照才支持C4定位。局部门控图内标准差仍<.001而上下文>.005才支持输入不足。逐点适配使P32较裸接净增至少20个命中支持部分恢复。

**记录**　半序列循环错位，AP 42.28077，AP75 45.11958，AP小9.48312。与对齐的AP小只差0.029点。

## N25same　F31A

[20261230T030736Z-6d0b575ab687](../experiments/runs/20261230T030736Z-6d0b575ab687/) · [completed](../experiments/runs/20261230T030736Z-6d0b575ab687/end.json) · [计划](../experiments/runs/20261230T030736Z-6d0b575ab687/plan.json) · [输入](../experiments/runs/20261230T030736Z-6d0b575ab687/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T030736Z-6d0b575ab687/start.json) · [原始流](../experiments/runs/20261230T030736Z-6d0b575ab687/streams/) · [输出](../experiments/runs/20261230T030736Z-6d0b575ab687/outputs/) · [汇总](../experiments/runs/20261230T030736Z-6d0b575ab687/outputs/summary.json) · [批注](../experiments/runs/20261230T030736Z-6d0b575ab687/notes/20261230T071858Z-794d9f3ec942.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `01c775fb7d40e4f906640f43f0bacc3b06f286b5`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320固定融合分支等输入范数5%，真C4、半序列错位、同C5。门控用局部或附加图均值输入，弱起点保留零初始化。无编码器用逐点或叠加均值岭映射。

**判据**　严格AP和AP小均高于两对照才支持C4定位。局部门控图内标准差仍<.001而上下文>.005才支持输入不足。逐点适配使P32较裸接净增至少20个命中支持部分恢复。

**记录**　等宽C5支路AP 42.39411，AP75 45.59055，AP小9.74877。真C4的AP75高0.045点，AP小反低0.237点，未同时胜两对照。

## N25local　F32B

[20261230T030852Z-ff5ae532bd43](../experiments/runs/20261230T030852Z-ff5ae532bd43/) · [completed](../experiments/runs/20261230T030852Z-ff5ae532bd43/end.json) · [计划](../experiments/runs/20261230T030852Z-ff5ae532bd43/plan.json) · [输入](../experiments/runs/20261230T030852Z-ff5ae532bd43/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T030852Z-ff5ae532bd43/start.json) · [原始流](../experiments/runs/20261230T030852Z-ff5ae532bd43/streams/) · [输出](../experiments/runs/20261230T030852Z-ff5ae532bd43/outputs/) · [汇总](../experiments/runs/20261230T030852Z-ff5ae532bd43/outputs/summary.json) · [批注](../experiments/runs/20261230T030852Z-ff5ae532bd43/notes/20261230T071858Z-0f8ea5582908.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `50b28f3bfee0554335bdeddbfe749c38aa093246`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320固定融合分支等输入范数5%，真C4、半序列错位、同C5。门控用局部或附加图均值输入，弱起点保留零初始化。无编码器用逐点或叠加均值岭映射。

**判据**　严格AP和AP小均高于两对照才支持C4定位。局部门控图内标准差仍<.001而上下文>.005才支持输入不足。逐点适配使P32较裸接净增至少20个命中支持部分恢复。

**记录**　5%增量与局部双范数门控，图内标准差均值0.000996，AP 42.45573，AP小9.51185。门控接近常数。

## N25context　F32B

[20261230T031024Z-c88c5bb6828d](../experiments/runs/20261230T031024Z-c88c5bb6828d/) · [completed](../experiments/runs/20261230T031024Z-c88c5bb6828d/end.json) · [计划](../experiments/runs/20261230T031024Z-c88c5bb6828d/plan.json) · [输入](../experiments/runs/20261230T031024Z-c88c5bb6828d/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T031024Z-c88c5bb6828d/start.json) · [原始流](../experiments/runs/20261230T031024Z-c88c5bb6828d/streams/) · [输出](../experiments/runs/20261230T031024Z-c88c5bb6828d/outputs/) · [汇总](../experiments/runs/20261230T031024Z-c88c5bb6828d/outputs/summary.json) · [批注](../experiments/runs/20261230T031024Z-c88c5bb6828d/notes/20261230T071859Z-7a89abef67b4.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `faa102fe0ab2f8586b86d14fe5c93c8d2ad49117`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320固定融合分支等输入范数5%，真C4、半序列错位、同C5。门控用局部或附加图均值输入，弱起点保留零初始化。无编码器用逐点或叠加均值岭映射。

**判据**　严格AP和AP小均高于两对照才支持C4定位。局部门控图内标准差仍<.001而上下文>.005才支持输入不足。逐点适配使P32较裸接净增至少20个命中支持部分恢复。

**记录**　同幅引入图均值，标准差0.001044，未达0.005，AP与局部门控同为42.45573。不能证明仅增加此类上下文即可解决。

## N25weakContext　F32B

[20261230T031150Z-c26a301c81a9](../experiments/runs/20261230T031150Z-c26a301c81a9/) · [completed](../experiments/runs/20261230T031150Z-c26a301c81a9/end.json) · [计划](../experiments/runs/20261230T031150Z-c26a301c81a9/plan.json) · [输入](../experiments/runs/20261230T031150Z-c26a301c81a9/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T031150Z-c26a301c81a9/start.json) · [原始流](../experiments/runs/20261230T031150Z-c26a301c81a9/streams/) · [输出](../experiments/runs/20261230T031150Z-c26a301c81a9/outputs/) · [汇总](../experiments/runs/20261230T031150Z-c26a301c81a9/outputs/summary.json) · [批注](../experiments/runs/20261230T031150Z-c26a301c81a9/notes/20261230T071859Z-a5d0b6092e26.json)

上级 `20261230T024213Z-de1daf4d6a9b`。登记源码 `e978525fadb16d47a032b99d2303f12fd6f87839`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。原320固定融合分支等输入范数5%，真C4、半序列错位、同C5。门控用局部或附加图均值输入，弱起点保留零初始化。无编码器用逐点或叠加均值岭映射。

**判据**　严格AP和AP小均高于两对照才支持C4定位。局部门控图内标准差仍<.001而上下文>.005才支持输入不足。逐点适配使P32较裸接净增至少20个命中支持部分恢复。

**记录**　上下文门控零增量起点，标准差0.000440，AP 42.35617，AP小9.84863。起点与约束同步改变，不作独立因果归因。

## N34　F35A F35B

[20261230T031327Z-0c6322d8db31](../experiments/runs/20261230T031327Z-0c6322d8db31/) · [completed](../experiments/runs/20261230T031327Z-0c6322d8db31/end.json) · [计划](../experiments/runs/20261230T031327Z-0c6322d8db31/plan.json) · [输入](../experiments/runs/20261230T031327Z-0c6322d8db31/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T031327Z-0c6322d8db31/start.json) · [原始流](../experiments/runs/20261230T031327Z-0c6322d8db31/streams/) · [输出](../experiments/runs/20261230T031327Z-0c6322d8db31/outputs/) · [汇总](../experiments/runs/20261230T031327Z-0c6322d8db31/outputs/summary.json) · [批注](../experiments/runs/20261230T031327Z-0c6322d8db31/notes/20261230T071859Z-508bfae12bad.json)

上级 `20261230T025652Z-c15ac490d458`。登记源码 `e347ba51896eaa909e5910fc804cf68f671e883d`，仓库入口 [dev_sensitivity.py](../dev_sensitivity.py)。

P128。核查锁分母两臂真实梯度与预测差，逐图删除复算五臂AP小。

**判据**　若两臂梯度完全相同则不归因。若逐图删除反号，原方向只作点估计。

**记录**　原320锁分母两臂最大梯度差0.00916，12799个分数、1个类别及12796个框变动。128次配对删图AP小差仍全为0，各自比保留低0.022至0.099点。不能从AP相同推出干预无差异。

## N35　F43A F43B

[20261230T031350Z-0857abc49664](../experiments/runs/20261230T031350Z-0857abc49664/) · [incomplete](../experiments/runs/20261230T031350Z-0857abc49664/end.json) · [计划](../experiments/runs/20261230T031350Z-0857abc49664/plan.json) · [输入](../experiments/runs/20261230T031350Z-0857abc49664/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T031350Z-0857abc49664/start.json) · [原始流](../experiments/runs/20261230T031350Z-0857abc49664/streams/) · [输出](../experiments/runs/20261230T031350Z-0857abc49664/outputs/) · 排除 · [批注](../experiments/runs/20261230T031350Z-0857abc49664/notes/20261230T071859Z-9c691fb62ef2.json)

上级 `20261230T025353Z-6ecdc7d847e7`。登记源码 `b1f217a6284f2c7060c0b9e6cd166974e2300510`，仓库入口 [dev_sensitivity.py](../dev_sensitivity.py)。

P128。同时剔除同一探针图，比较原320三名单与均摊减权相对基准的AP差。

**判据**　128次差均正只支持抗单图删除。存在变号则局部判断保留单图敏感边界，不以128次为独立种子。

**记录**　中断后原件恢复。八组事件和汇总存在，原退出码、结束事件和运行后清单缺失，按不完整排除。N36只核验已存数组和指纹。

## N36　F43A F43B

[20261230T071842Z-3739a583b279](../experiments/runs/20261230T071842Z-3739a583b279/) · [completed](../experiments/runs/20261230T071842Z-3739a583b279/end.json) · [计划](../experiments/runs/20261230T071842Z-3739a583b279/plan.json) · [输入](../experiments/runs/20261230T071842Z-3739a583b279/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T071842Z-3739a583b279/start.json) · [原始流](../experiments/runs/20261230T071842Z-3739a583b279/streams/) · [输出](../experiments/runs/20261230T071842Z-3739a583b279/outputs/) · [汇总](../experiments/runs/20261230T071842Z-3739a583b279/outputs/summary.json) · [批注](../experiments/runs/20261230T071842Z-3739a583b279/notes/20261230T071900Z-ae4f7a9bf4bf.json)

上级 `20261230T031350Z-0857abc49664`。登记源码 `880de4bc12785759859ad0d2e0178d09bcf51d52`，仓库入口 [dev_recovery_check.py](../dev_recovery_check.py)。

P128。仅以原始数组重建每臂差值极值与正向次数并比对摘要。

**判据**　全部原清单指纹、臂名、条数、极值、正向次数一致才报告保存数组的方向，不能恢复退出码或替代原完整执行。

**记录**　原36项输入指纹、8臂×128个AP、全部配对差极值及正向次数一致。7个非基准臂保存的128次差各自均正，最小+0.04767点。仅报告存量数组一致性，不恢复N35完成状态，不能替代独立训练。

## N25o137aligned　F31A

[20261230T072218Z-6ed333ad1027](../experiments/runs/20261230T072218Z-6ed333ad1027/) · [failed](../experiments/runs/20261230T072218Z-6ed333ad1027/end.json) · [计划](../experiments/runs/20261230T072218Z-6ed333ad1027/plan.json) · [输入](../experiments/runs/20261230T072218Z-6ed333ad1027/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T072218Z-6ed333ad1027/start.json) · [原始流](../experiments/runs/20261230T072218Z-6ed333ad1027/streams/) · [未产出，见封存清单](../experiments/runs/20261230T072218Z-6ed333ad1027/end.json) · 排除 · [批注](../experiments/runs/20261230T072218Z-6ed333ad1027/notes/20261230T075856Z-0c29fc7a8d81.json)

上级 `20261230T030438Z-a6000cc2a0f5`。登记源码 `64e2e8ddb25af8953993b7621c12ecb31191a44a`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。只换训练排列，零初始化不变。aligned

**判据**　连同42，三次均同时胜两个对照的两项才削弱F31A，交叉保留未决。

**记录**　启动缺少占位参数，screen.py读取argv[1]时报IndexError，尚未训练。排除，保留原计划并以子编号补参数重试。

## N25o137aligned　F31A

[20261230T072237Z-a96d3b4e9001](../experiments/runs/20261230T072237Z-a96d3b4e9001/) · [completed](../experiments/runs/20261230T072237Z-a96d3b4e9001/end.json) · [计划](../experiments/runs/20261230T072237Z-a96d3b4e9001/plan.json) · [输入](../experiments/runs/20261230T072237Z-a96d3b4e9001/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T072237Z-a96d3b4e9001/start.json) · [原始流](../experiments/runs/20261230T072237Z-a96d3b4e9001/streams/) · [输出](../experiments/runs/20261230T072237Z-a96d3b4e9001/outputs/) · [汇总](../experiments/runs/20261230T072237Z-a96d3b4e9001/outputs/summary.json) · [批注](../experiments/runs/20261230T072237Z-a96d3b4e9001/notes/20261230T075856Z-02476651771b.json)

上级 `20261230T072218Z-6ed333ad1027`。登记源码 `4b7cb0022a22ec534fab66e94f251d788fd5739e`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。只换训练排列，零初始化不变。aligned

**判据**　连同42，三次均同时胜两个对照的两项才削弱F31A，交叉保留未决。

**记录**　aligned，排列种子137。P128 AP75 45.92431，AP小 8.95826，AP 42.21931。固定5%输入幅度。三臂只比较同序，不据一臂推断稳定性。

## N25o137shift　F31A

[20261230T072354Z-c81dcea9e9c6](../experiments/runs/20261230T072354Z-c81dcea9e9c6/) · [completed](../experiments/runs/20261230T072354Z-c81dcea9e9c6/end.json) · [计划](../experiments/runs/20261230T072354Z-c81dcea9e9c6/plan.json) · [输入](../experiments/runs/20261230T072354Z-c81dcea9e9c6/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T072354Z-c81dcea9e9c6/start.json) · [原始流](../experiments/runs/20261230T072354Z-c81dcea9e9c6/streams/) · [输出](../experiments/runs/20261230T072354Z-c81dcea9e9c6/outputs/) · [汇总](../experiments/runs/20261230T072354Z-c81dcea9e9c6/outputs/summary.json) · [批注](../experiments/runs/20261230T072354Z-c81dcea9e9c6/notes/20261230T075857Z-06b8cc3ca785.json)

上级 `20261230T030613Z-eaa4e8231d1f`。登记源码 `2471a95cbce74acf06d1a2846d027d53ddd54f0c`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。只换训练排列，零初始化不变。shift

**判据**　连同42，三次均同时胜两个对照的两项才削弱F31A，交叉保留未决。

**记录**　shift，排列种子137。P128 AP75 45.01059，AP小 9.19837，AP 42.08550。固定5%输入幅度。三臂只比较同序，不据一臂推断稳定性。

## N25o137same　F31A

[20261230T072507Z-8f691aa0385b](../experiments/runs/20261230T072507Z-8f691aa0385b/) · [completed](../experiments/runs/20261230T072507Z-8f691aa0385b/end.json) · [计划](../experiments/runs/20261230T072507Z-8f691aa0385b/plan.json) · [输入](../experiments/runs/20261230T072507Z-8f691aa0385b/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T072507Z-8f691aa0385b/start.json) · [原始流](../experiments/runs/20261230T072507Z-8f691aa0385b/streams/) · [输出](../experiments/runs/20261230T072507Z-8f691aa0385b/outputs/) · [汇总](../experiments/runs/20261230T072507Z-8f691aa0385b/outputs/summary.json) · [批注](../experiments/runs/20261230T072507Z-8f691aa0385b/notes/20261230T075857Z-c5740e11c0f2.json)

上级 `20261230T030736Z-6d0b575ab687`。登记源码 `1203b1aecdbab502d154770eb1e0512d00322566`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。只换训练排列，零初始化不变。same

**判据**　连同42，三次均同时胜两个对照的两项才削弱F31A，交叉保留未决。

**记录**　same，排列种子137。P128 AP75 45.68971，AP小 9.14145，AP 42.16354。固定5%输入幅度。三臂只比较同序，不据一臂推断稳定性。

## N25o2027aligned　F31A

[20261230T072625Z-a099235b97b4](../experiments/runs/20261230T072625Z-a099235b97b4/) · [completed](../experiments/runs/20261230T072625Z-a099235b97b4/end.json) · [计划](../experiments/runs/20261230T072625Z-a099235b97b4/plan.json) · [输入](../experiments/runs/20261230T072625Z-a099235b97b4/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T072625Z-a099235b97b4/start.json) · [原始流](../experiments/runs/20261230T072625Z-a099235b97b4/streams/) · [输出](../experiments/runs/20261230T072625Z-a099235b97b4/outputs/) · [汇总](../experiments/runs/20261230T072625Z-a099235b97b4/outputs/summary.json) · [批注](../experiments/runs/20261230T072625Z-a099235b97b4/notes/20261230T075858Z-0bb045788fa3.json)

上级 `20261230T030438Z-a6000cc2a0f5`。登记源码 `ddfe4054a9284feece9e515551e1f2a1fedd8628`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。只换训练排列，零初始化不变。aligned

**判据**　连同42，三次均同时胜两个对照的两项才削弱F31A，交叉保留未决。

**记录**　aligned，排列种子2027。P128 AP75 46.16303，AP小 9.46609，AP 42.58701。固定5%输入幅度。三臂只比较同序，不据一臂推断稳定性。

## N25o2027shift　F31A

[20261230T072742Z-066f7649c4c2](../experiments/runs/20261230T072742Z-066f7649c4c2/) · [completed](../experiments/runs/20261230T072742Z-066f7649c4c2/end.json) · [计划](../experiments/runs/20261230T072742Z-066f7649c4c2/plan.json) · [输入](../experiments/runs/20261230T072742Z-066f7649c4c2/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T072742Z-066f7649c4c2/start.json) · [原始流](../experiments/runs/20261230T072742Z-066f7649c4c2/streams/) · [输出](../experiments/runs/20261230T072742Z-066f7649c4c2/outputs/) · [汇总](../experiments/runs/20261230T072742Z-066f7649c4c2/outputs/summary.json) · [批注](../experiments/runs/20261230T072742Z-066f7649c4c2/notes/20261230T075858Z-fa5395f2ba65.json)

上级 `20261230T030613Z-eaa4e8231d1f`。登记源码 `25618608a7ad1566b94080bb6d86c0ef8ed59612`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。只换训练排列，零初始化不变。shift

**判据**　连同42，三次均同时胜两个对照的两项才削弱F31A，交叉保留未决。

**记录**　shift，排列种子2027。P128 AP75 45.28009，AP小 9.29855，AP 42.21720。固定5%输入幅度。三臂只比较同序，不据一臂推断稳定性。

## N25o2027same　F31A

[20261230T072902Z-4fe55e95196f](../experiments/runs/20261230T072902Z-4fe55e95196f/) · [completed](../experiments/runs/20261230T072902Z-4fe55e95196f/end.json) · [计划](../experiments/runs/20261230T072902Z-4fe55e95196f/plan.json) · [输入](../experiments/runs/20261230T072902Z-4fe55e95196f/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T072902Z-4fe55e95196f/start.json) · [原始流](../experiments/runs/20261230T072902Z-4fe55e95196f/streams/) · [输出](../experiments/runs/20261230T072902Z-4fe55e95196f/outputs/) · [汇总](../experiments/runs/20261230T072902Z-4fe55e95196f/outputs/summary.json) · [批注](../experiments/runs/20261230T072902Z-4fe55e95196f/notes/20261230T075858Z-3db7b102f518.json)

上级 `20261230T030736Z-6d0b575ab687`。登记源码 `e063e21995ca5e34f99a47c0cc8dff2e1f503d5a`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。只换训练排列，零初始化不变。same

**判据**　连同42，三次均同时胜两个对照的两项才削弱F31A，交叉保留未决。

**记录**　same，排列种子2027。P128 AP75 45.72099，AP小 9.47685，AP 42.33441。固定5%输入幅度。三臂只比较同序，不据一臂推断稳定性。

## N37s42　F23B

[20261230T073024Z-348548dae461](../experiments/runs/20261230T073024Z-348548dae461/) · [completed](../experiments/runs/20261230T073024Z-348548dae461/end.json) · [计划](../experiments/runs/20261230T073024Z-348548dae461/plan.json) · [输入](../experiments/runs/20261230T073024Z-348548dae461/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T073024Z-348548dae461/start.json) · [原始流](../experiments/runs/20261230T073024Z-348548dae461/streams/) · [输出](../experiments/runs/20261230T073024Z-348548dae461/outputs/) · [汇总](../experiments/runs/20261230T073024Z-348548dae461/outputs/summary.json) · [批注](../experiments/runs/20261230T073024Z-348548dae461/notes/20261230T075859Z-13251368d4f1.json)

上级 `20261230T022237Z-5bd554f1a88c`。登记源码 `a329f874f4776262a38ff59e4126552090a10701`，仓库入口 [dev_forward.py](../dev_forward.py)。

D32。第4/5/6层各自从完整状态单独旋转自注意力输出。逐槽正交随机方向，固定原范数，后续层正常。反向为确定对照。

**判据**　三种子各至少两层均随角度单调损失且90°比完整低至少1 APnc才支持局部方向敏感，不能解释原同槽的主因。

**记录**　完整APnc 57.0424，第4至6层分别单独旋转90°为56.1640、57.8517、55.9611，180°为55.6709、55.7556、56.0109。固定单层输入，反向确定，种子只改变正交方向。

## N37s137　F23B

[20261230T073236Z-2938df46e284](../experiments/runs/20261230T073236Z-2938df46e284/) · [completed](../experiments/runs/20261230T073236Z-2938df46e284/end.json) · [计划](../experiments/runs/20261230T073236Z-2938df46e284/plan.json) · [输入](../experiments/runs/20261230T073236Z-2938df46e284/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T073236Z-2938df46e284/start.json) · [原始流](../experiments/runs/20261230T073236Z-2938df46e284/streams/) · [输出](../experiments/runs/20261230T073236Z-2938df46e284/outputs/) · [汇总](../experiments/runs/20261230T073236Z-2938df46e284/outputs/summary.json) · [批注](../experiments/runs/20261230T073236Z-2938df46e284/notes/20261230T075859Z-91f679964859.json)

上级 `20261230T022237Z-5bd554f1a88c`。登记源码 `36c1977623e3d8ad44df9f3ef98ba7eeb73ae122`，仓库入口 [dev_forward.py](../dev_forward.py)。

D32。第4/5/6层各自从完整状态单独旋转自注意力输出。逐槽正交随机方向，固定原范数，后续层正常。反向为确定对照。

**判据**　三种子各至少两层均随角度单调损失且90°比完整低至少1 APnc才支持局部方向敏感，不能解释原同槽的主因。

**记录**　完整APnc 57.0424，第4至6层分别单独旋转90°为55.5823、55.7964、56.1698，180°为55.6709、55.7556、56.0109。固定单层输入，反向确定，种子只改变正交方向。

## N37s2027　F23B

[20261230T073432Z-1b4feeade97c](../experiments/runs/20261230T073432Z-1b4feeade97c/) · [completed](../experiments/runs/20261230T073432Z-1b4feeade97c/end.json) · [计划](../experiments/runs/20261230T073432Z-1b4feeade97c/plan.json) · [输入](../experiments/runs/20261230T073432Z-1b4feeade97c/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T073432Z-1b4feeade97c/start.json) · [原始流](../experiments/runs/20261230T073432Z-1b4feeade97c/streams/) · [输出](../experiments/runs/20261230T073432Z-1b4feeade97c/outputs/) · [汇总](../experiments/runs/20261230T073432Z-1b4feeade97c/outputs/summary.json) · [批注](../experiments/runs/20261230T073432Z-1b4feeade97c/notes/20261230T075859Z-555253ded9b7.json)

上级 `20261230T022237Z-5bd554f1a88c`。登记源码 `d09da39f17cb246202abff57578cee5e51c3689f`，仓库入口 [dev_forward.py](../dev_forward.py)。

D32。第4/5/6层各自从完整状态单独旋转自注意力输出。逐槽正交随机方向，固定原范数，后续层正常。反向为确定对照。

**判据**　三种子各至少两层均随角度单调损失且90°比完整低至少1 APnc才支持局部方向敏感，不能解释原同槽的主因。

**记录**　完整APnc 57.0424，第4至6层分别单独旋转90°为55.7078、55.8101、57.2409，180°为55.6709、55.7556、56.0109。固定单层输入，反向确定，种子只改变正交方向。

## N38　F25B

[20261230T073625Z-816cff204d97](../experiments/runs/20261230T073625Z-816cff204d97/) · [completed](../experiments/runs/20261230T073625Z-816cff204d97/end.json) · [计划](../experiments/runs/20261230T073625Z-816cff204d97/plan.json) · [输入](../experiments/runs/20261230T073625Z-816cff204d97/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T073625Z-816cff204d97/start.json) · [原始流](../experiments/runs/20261230T073625Z-816cff204d97/streams/) · [输出](../experiments/runs/20261230T073625Z-816cff204d97/outputs/) · [汇总](../experiments/runs/20261230T073625Z-816cff204d97/outputs/summary.json) · [批注](../experiments/runs/20261230T073625Z-816cff204d97/notes/20261230T075900Z-ce7873c43133.json)

上级 `20261230T022603Z-8901c057a7d1`。登记源码 `466dc726ebf7cfb26cf6044f35c5aaff76389fc6`，仓库入口 [dev_forward.py](../dev_forward.py)。

D32。第2–5层各更新30%。核心及同数近邻按奇偶层各更新两次，远端同数对照交换时相，余位固定。第6层共用原近邻表。四格配对。

**判据**　两核心相位均同向且均差>1点并增加小目标命中支持同步，反向削弱。D32仅条件筛查，核心为空无对比，不外推。

**记录**　D32同步减错层，两相位APnc差−0.69937与+0.16833，小目标各多2和1个。APnc异号且平均−0.266点，不支持稳定同步增益。需更多有核心的图并轮换远端对照。

## N39　F30A F30B

[20261230T073837Z-9e21b2f48f4a](../experiments/runs/20261230T073837Z-9e21b2f48f4a/) · [interrupted](../experiments/runs/20261230T073837Z-9e21b2f48f4a/end.json) · [计划](../experiments/runs/20261230T073837Z-9e21b2f48f4a/plan.json) · [输入](../experiments/runs/20261230T073837Z-9e21b2f48f4a/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T073837Z-9e21b2f48f4a/start.json) · [原始流](../experiments/runs/20261230T073837Z-9e21b2f48f4a/streams/) · [输出](../experiments/runs/20261230T073837Z-9e21b2f48f4a/outputs/) · 排除 · [批注](../experiments/runs/20261230T073837Z-9e21b2f48f4a/notes/20261230T075900Z-81a6901b18e9.json)

上级 `20261230T023135Z-29b056b957db`。登记源码 `6eb215919bb276be3b50abf297772b695a14ff9f`，仓库入口 [dev_more.py](../dev_more.py)。

D32三图。D32按长宽比排序，取最小、中位下、最大各一，预解码，每图预热一对再各5次AB与BA。另计读解码、选窗和坐标合并，不加NMS。

**判据**　两顺序均三图编码比<1且按平方和比严格同序支持局部趋势。模型比跨序翻转至少两图支持顺序敏感。仅三图不能区分形状与token。

**记录**　180秒中断。三档图各有10、10、2组完整计时及独立预热，原运行无汇总。排除为独立完成证据，仅由关联续跑核对并复用完整记录。

## N40　F37A

[20261230T074149Z-04fef2c1cbde](../experiments/runs/20261230T074149Z-04fef2c1cbde/) · [completed](../experiments/runs/20261230T074149Z-04fef2c1cbde/end.json) · [计划](../experiments/runs/20261230T074149Z-04fef2c1cbde/plan.json) · [输入](../experiments/runs/20261230T074149Z-04fef2c1cbde/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T074149Z-04fef2c1cbde/start.json) · [原始流](../experiments/runs/20261230T074149Z-04fef2c1cbde/streams/) · [输出](../experiments/runs/20261230T074149Z-04fef2c1cbde/outputs/) · [汇总](../experiments/runs/20261230T074149Z-04fef2c1cbde/outputs/summary.json) · [批注](../experiments/runs/20261230T074149Z-04fef2c1cbde/notes/20261230T075901Z-72a72b8f709b.json)

上级 `20261230T025436Z-7045d3217fc0`。登记源码 `097ef8444910a02b6ef6fdc0271bd7dfea2ecd92`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。重建800隐藏态，原T128后96图24批与P128，沿用N21阈值及改配。

**判据**　至少20改配批且整头区间全正支持局部预测，全负削弱。偏置仅对照。

**记录**　800新增24批中17批改配，未达20。整头余弦差+0.02884，区间−0.04819至+0.12760，偏置+0.03584，区间−0.08294至+0.19298。两者均跨零，需新增图。

## N25hood　F32B

[20261230T075300Z-0086d4e0ee8a](../experiments/runs/20261230T075300Z-0086d4e0ee8a/) · [completed](../experiments/runs/20261230T075300Z-0086d4e0ee8a/end.json) · [计划](../experiments/runs/20261230T075300Z-0086d4e0ee8a/plan.json) · [输入](../experiments/runs/20261230T075300Z-0086d4e0ee8a/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T075300Z-0086d4e0ee8a/start.json) · [原始流](../experiments/runs/20261230T075300Z-0086d4e0ee8a/streams/) · [输出](../experiments/runs/20261230T075300Z-0086d4e0ee8a/outputs/) · [汇总](../experiments/runs/20261230T075300Z-0086d4e0ee8a/outputs/summary.json) · [批注](../experiments/runs/20261230T075300Z-0086d4e0ee8a/notes/20261230T075901Z-aee4c9630727.json)

上级 `20261230T031024Z-c88c5bb6828d`。登记源码 `27926fbef5dd5f93c8c7ad6ad4126a31e90effb6`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。按图双路范数叠加3×3均值，位置对应。固定5%增量，配对既有N25local及N25context。

**判据**　仅对应邻域超过.005且AP小超过局部、图均和打乱才支持空间上下文。P128未训练但已查看，不能替代新增样本。

**记录**　hood，排列种子42。P128 AP75 45.64625，AP小 9.49207，AP 42.45312。门控图内标准差均值 0.0024779，同图探索，新增独立样本前不外推。

## N25permuted　F32B

[20261230T075429Z-b68ee9fbae8b](../experiments/runs/20261230T075429Z-b68ee9fbae8b/) · [completed](../experiments/runs/20261230T075429Z-b68ee9fbae8b/end.json) · [计划](../experiments/runs/20261230T075429Z-b68ee9fbae8b/plan.json) · [输入](../experiments/runs/20261230T075429Z-b68ee9fbae8b/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T075429Z-b68ee9fbae8b/start.json) · [原始流](../experiments/runs/20261230T075429Z-b68ee9fbae8b/streams/) · [输出](../experiments/runs/20261230T075429Z-b68ee9fbae8b/outputs/) · [汇总](../experiments/runs/20261230T075429Z-b68ee9fbae8b/outputs/summary.json) · [批注](../experiments/runs/20261230T075429Z-b68ee9fbae8b/notes/20261230T075901Z-75e801529c64.json)

上级 `20261230T031024Z-c88c5bb6828d`。登记源码 `5351f7ec4c396085f0afdce19e887a011c5d4b64`，仓库入口 [dev_arms.py](../dev_arms.py)。

T128 / P128。按图双路范数叠加3×3均值，同一图内固定共同打乱均值。固定5%增量，配对既有N25local及N25context。

**判据**　仅对应邻域超过.005且AP小超过局部、图均和打乱才支持空间上下文。P128未训练但已查看，不能替代新增样本。

**记录**　permuted，排列种子42。P128 AP75 45.63699，AP小 9.48240，AP 42.48569。门控图内标准差均值 0.0000481，同图探索，新增独立样本前不外推。

## N41　F49A

[20261230T075559Z-bd27c90d86ce](../experiments/runs/20261230T075559Z-bd27c90d86ce/) · [completed](../experiments/runs/20261230T075559Z-bd27c90d86ce/end.json) · [计划](../experiments/runs/20261230T075559Z-bd27c90d86ce/plan.json) · [输入](../experiments/runs/20261230T075559Z-bd27c90d86ce/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T075559Z-bd27c90d86ce/start.json) · [原始流](../experiments/runs/20261230T075559Z-bd27c90d86ce/streams/) · [输出](../experiments/runs/20261230T075559Z-bd27c90d86ce/outputs/) · [汇总](../experiments/runs/20261230T075559Z-bd27c90d86ce/outputs/summary.json) · [批注](../experiments/runs/20261230T075559Z-bd27c90d86ce/notes/20261230T075901Z-213ccd7c2ad3.json)

上级 `20261230T024600Z-fab01b7b4e35`。登记源码 `486ea8011993f0d9c936ccbf49a3323ce8a1c569`，仓库入口 [dev_official.py](../dev_official.py)。

T128 P128。固定N28阈值。另取RT归档train0–7，与D64不重叠，T/P分开列出。比较前300、全局100和每类首个保底后填满100。

**判据**　至少20损失图且低频占损失过半、份额差区间全正、保底低频净差全正才支持训练图局部富集，份额差全负削弱。不能代替新验证图。

**记录**　训练图损失21项中低频仅1，原304/1631。频次份额差区间−21.47至−3.63个百分点，等额保底低频净差−1。局部削弱富集，只有16张损失图，未决原D64 AP归因。

## N39R　F30A F30B

[20261230T075640Z-594584ea50c5](../experiments/runs/20261230T075640Z-594584ea50c5/) · [completed](../experiments/runs/20261230T075640Z-594584ea50c5/end.json) · [计划](../experiments/runs/20261230T075640Z-594584ea50c5/plan.json) · [输入](../experiments/runs/20261230T075640Z-594584ea50c5/inputs.jsonl) · [启动与环境](../experiments/runs/20261230T075640Z-594584ea50c5/start.json) · [原始流](../experiments/runs/20261230T075640Z-594584ea50c5/streams/) · [输出](../experiments/runs/20261230T075640Z-594584ea50c5/outputs/) · [汇总](../experiments/runs/20261230T075640Z-594584ea50c5/outputs/summary.json) · [批注](../experiments/runs/20261230T075640Z-594584ea50c5/notes/20261230T075902Z-8c24ade1819f.json)

上级 `20261230T073837Z-9e21b2f48f4a`。登记源码 `96609eb44ce8c985a8fd0db373dcf252b39b19e1`，仓库入口 [dev_more.py](../dev_more.py)。

D32三图。D32按长宽比排序，取最小、中位下、最大各一，预解码，每图预热一对再各5次AB与BA。另计读解码、选窗和坐标合并，不加NMS。

**判据**　两顺序均三图编码比<1且按平方和比严格同序支持局部趋势。模型比跨序翻转至少两图支持顺序敏感。仅三图不能区分形状与token。

**记录**　复核22对并补8对。按长宽比升序，双调用先行与整图先行的编码器时间比分别为1.398/0.726、0.924/0.932、0.991/1.069，模型时间比仅中档跨1。两项判据均未过，三图且第三图跨进程。

## P 系列　开发扩样与恢复

### P01　F03A F08A F15A F15B F17B F19A F20B F21A F21B F23B F24B F25B F31A F32B F37A F49A

[20261230T080758Z-3fea4baf2b3d](../experiments/runs/20261230T080758Z-3fea4baf2b3d/) · [父记录 20261228T193550Z-e19f136dcbcf](../experiments/runs/20261228T193550Z-e19f136dcbcf/) · [冻结计划](../experiments/runs/20261230T080758Z-3fea4baf2b3d/plan.json) · [启动与环境](../experiments/runs/20261230T080758Z-3fea4baf2b3d/start.json) · [incomplete](../experiments/runs/20261230T080758Z-3fea4baf2b3d/end.json) · [invalid](../experiments/runs/20261230T080758Z-3fea4baf2b3d/notes/20261230T190757Z-cc91aa2c4abd.json)

**设计**　冻结顺序新增验证图、训练图与恢复RT权重 COCO开发序[0,512)，train子集[128,160)。

**判据**　仅完整且通过校验的对应子集可进入后续，缺项原样列出。

**排除**　原登记仅两件，无可归入此编号的下载产物。P00核对来源，P01R按原名单另行获取。

### P00　F03A F08A F15A F15B F17B F19A F20B F21A F21B F23B F24B F25B F31A F32B F37A F49A

[20261230T190822Z-949e8bcef2a9](../experiments/runs/20261230T190822Z-949e8bcef2a9/) · [父记录 20261230T080758Z-3fea4baf2b3d](../experiments/runs/20261230T080758Z-3fea4baf2b3d/) · [冻结计划](../experiments/runs/20261230T190822Z-949e8bcef2a9/plan.json) · [启动与环境](../experiments/runs/20261230T190822Z-949e8bcef2a9/start.json) · [completed](../experiments/runs/20261230T190822Z-949e8bcef2a9/end.json) · [engineering](../experiments/runs/20261230T190822Z-949e8bcef2a9/notes/20261230T191004Z-6fa221d02962.json)

**设计**　核对开发/训练名单与完整旧 SHA，再取回原权重和官方标注包。 COCO开发序[0,512)，train子集[128,160)。

**判据**　名单唯一且无交叉，仅接受与N19R/N27完整散列一致的文件，缺失停用。

**材料核验**　官方标注包252907541字节，R50为166618694字节，均与历史完整SHA一致。开发序与训练子集ID交集空，图片另核。

### P01R　F03A F08A F15A F15B F17B F19A F20B F21A F21B F23B F24B F25B F31A F32B F37A F49A

[20261230T190847Z-1fb5cd0a4426](../experiments/runs/20261230T190847Z-1fb5cd0a4426/) · [父记录 20261230T080758Z-3fea4baf2b3d](../experiments/runs/20261230T080758Z-3fea4baf2b3d/) · [冻结计划](../experiments/runs/20261230T190847Z-1fb5cd0a4426/plan.json) · [启动与环境](../experiments/runs/20261230T190847Z-1fb5cd0a4426/start.json) · [completed](../experiments/runs/20261230T190847Z-1fb5cd0a4426/end.json) · [engineering](../experiments/runs/20261230T190847Z-1fb5cd0a4426/notes/20261230T191005Z-129f43093ebb.json)

**设计**　冻结顺序新增验证图、训练图与恢复RT权重 COCO开发序[0,512)，train子集[128,160)。

**判据**　仅完整且通过校验的对应子集可进入后续，缺项原样列出。

**材料核验**　P01关联重取547件，缺0。512张开发图、32张训练图及3件RT文件。并不推定P01成功。进一步核对历史复用和散列。

### P02　P01R

[20261230T191007Z-6b450b338d30](../experiments/runs/20261230T191007Z-6b450b338d30/) · [父记录 20261230T190847Z-1fb5cd0a4426](../experiments/runs/20261230T190847Z-1fb5cd0a4426/) · [冻结计划](../experiments/runs/20261230T191007Z-6b450b338d30/plan.json) · [启动与环境](../experiments/runs/20261230T191007Z-6b450b338d30/start.json) · [completed](../experiments/runs/20261230T191007Z-6b450b338d30/end.json) · [engineering](../experiments/runs/20261230T191007Z-6b450b338d30/notes/20261230T191043Z-f1ff95ad173b.json)

**设计**　核验图、权重、名单、旧输入、许可编号 COCO开发序[0,512)，train子集[128,160)。

**判据**　D256逐张同哈希，E256旧图片输入未登记，材料齐全且无重复才继续。训练图历史复用单列。

**材料核验**　D256全部逐图散列相同，开发扩展256、T加32未在所核历史图片清单中命中。全544张无重复；T的标注和旧预测有复用，不视为独立验证。

### P03　F03A F08A F15A F15B F17B F19A F20B F21A F21B F23B F24B F25B F30A F30B

[20261230T191045Z-24595d6abc30](../experiments/runs/20261230T191045Z-24595d6abc30/) · [父记录 20261230T191007Z-6b450b338d30](../experiments/runs/20261230T191007Z-6b450b338d30/) · [冻结计划](../experiments/runs/20261230T191045Z-24595d6abc30/plan.json) · [启动与环境](../experiments/runs/20261230T191045Z-24595d6abc30/start.json) · [completed](../experiments/runs/20261230T191045Z-24595d6abc30/end.json) · [engineering](../experiments/runs/20261230T191045Z-24595d6abc30/notes/20261230T191915Z-6fd622ec061c.json)

**设计**　仅新增256图，800/1333。留存6层全槽及前128张第3层状态、前64张编码器输入；同前缀分数/同类NMS .7回填 ×25/50/75三层尾段配对。 E256 = COCO val2017 固定序 [256,512)。

**判据**　仅完整名单和有限输出可用于后续，不在此选择方法。后续对照与方向单列。

**材料核验**　E256仅顺序扩样。6层完整原件、6个预算臂各256图、128个前缀和64个编码器输入，后续按计划配对重放。

### P11　F03A F08A F15A F15B F17B F19A F20B F21A F21B Q15A

[20261230T191917Z-acf1dbf64129](../experiments/runs/20261230T191917Z-acf1dbf64129/) · [父记录 20261230T191045Z-24595d6abc30](../experiments/runs/20261230T191045Z-24595d6abc30/) · [冻结计划](../experiments/runs/20261230T191917Z-acf1dbf64129/plan.json) · [启动与环境](../experiments/runs/20261230T191917Z-acf1dbf64129/start.json) · [completed](../experiments/runs/20261230T191917Z-acf1dbf64129/end.json) · [inconclusive](../experiments/runs/20261230T191917Z-acf1dbf64129/notes/20261230T192151Z-c4f0baa6f79d.json)

**设计**　新图重放N09、M12、N33、N06、N02、N03R、N31。各项按冻结定义，不把未显著视为等效。 E256 = COCO val2017 固定序 [256,512)。

**判据**　F03原槽首次跌破时仍有同类替补占比区间高于一半且20图才支持先后，低于一半削弱。F08面积>1占比高于一半且扩减缩IoU区间均正支持，均反向削弱。F15密度3档及与人/横幅交叉，共同层双向标准化，两个划分均≥1000有效重抽且均差缩半支持A、均全正支持B。F17同图可比≥100图且非零≥20，近邻风险差区间正支持、负削弱。F19去中位并列K25两组均≥20变化图，组差区间正支持、负削弱。F20新增IoU<.6过半且严格净差区间全负且AP75下降大于AP50支持；反向且低质占比区间低于半削弱。F21A严格覆盖与AP交互区间均正且高额覆盖净增支持。B仅AP区间正且几何不增、留一类反号支持。Q15仅局部计数诊断。

**条件对照**　E256几何回退仅7图，内区偏大比例0.498–0.557，近邻可比41图，K25两组变化8/18图。双向标准化的误报超额仍正，另做负槽分解。调配净增36/23但AP损失0.788，四格AP交互跨零。按事前开发上限补不足事件。

### P04　F37A

[20261230T191954Z-39a58eed89f8](../experiments/runs/20261230T191954Z-39a58eed89f8/) · [父记录 20261230T074149Z-04fef2c1cbde](../experiments/runs/20261230T074149Z-04fef2c1cbde/) · [冻结计划](../experiments/runs/20261230T191954Z-39a58eed89f8/plan.json) · [启动与环境](../experiments/runs/20261230T191954Z-39a58eed89f8/start.json) · [completed](../experiments/runs/20261230T191954Z-39a58eed89f8/end.json) · [inconclusive](../experiments/runs/20261230T191954Z-39a58eed89f8/notes/20261230T192151Z-4b03db15dcad.json)

**设计**　新T32沿用N40 800/1333、每改配代价≤.13517与原P128隐藏态。逐4图，新增合格批与原N40的17批按原定义合并，新增另列。 train子集[128,160)及旧N40 T96/P128，训练图仅作局部探针。

**判据**　合计至少20批，整头区间全正支持、全负削弱，新增方向冲突不判，不并入原选阈值批。

**条件对照**　8批仅3批改配，整头新增−0.01222，与既有17批合并+0.02268，区间−0.04233至+0.11572，方向冲突。同步后外层调度脚本路径错误，未启动下一实验，原始终端存于validation-history/P04-dispatch.log。

### P06　F31A F32B

[20261230T192153Z-e8dcdd7c3063](../experiments/runs/20261230T192153Z-e8dcdd7c3063/) · [父记录 20261230T191007Z-6b450b338d30](../experiments/runs/20261230T191007Z-6b450b338d30/) · [冻结计划](../experiments/runs/20261230T192153Z-e8dcdd7c3063/plan.json) · [启动与环境](../experiments/runs/20261230T192153Z-e8dcdd7c3063/start.json) · [completed](../experiments/runs/20261230T192153Z-e8dcdd7c3063/end.json) · [engineering](../experiments/runs/20261230T192153Z-e8dcdd7c3063/notes/20261230T192536Z-54166ec1e2f1.json)

**设计**　冻结320/533提取同网格C4与C5，复用历史适配器，无更新。 E256 = COCO val2017 固定序 [256,512)。

**判据**　只接受256张齐全且形状相等、无填充的网格，单独不判断。

**材料核验**　E256原图逐张生成320/533同网格C4、C5及位置张量，256份完整，未更新参数。

### P16　F15A F15B

[20261230T192348Z-9c9b9501b562](../experiments/runs/20261230T192348Z-9c9b9501b562/) · [父记录 20261230T191917Z-acf1dbf64129](../experiments/runs/20261230T191917Z-acf1dbf64129/) · [冻结计划](../experiments/runs/20261230T192348Z-9c9b9501b562/plan.json) · [启动与环境](../experiments/runs/20261230T192348Z-9c9b9501b562/start.json) · [completed](../experiments/runs/20261230T192348Z-9c9b9501b562/end.json) · [inconclusive](../experiments/runs/20261230T192348Z-9c9b9501b562/notes/20261230T192537Z-5db13b753da8.json)

**设计**　核对scoring.py的分数及标签，负槽数与条件尾率按两个顺序做加法分解；按P128图重抽第65名负槽阈值，仅量化不确定性，不改阈值。 E256 = COCO val2017 固定序 [256,512)。

**判据**　沿用P11两分层门槛。两顺序尾率贡献均全正、均大于差的一半且阈值敏感性超额全正才保留组内局部方向，反之标明受限。不能排除未观测构成。

**条件对照**　重建原阈值0.937510848一致。密度内两顺序尾率贡献+0.305、+0.316，交叉分层+0.351、+0.300，均过半且区间全正。重抽阈值后E每图超额区间0.172–0.574。局部支持F15B，未识别其他场景因素。

### P17　F03A F08A F15A F15B F17B F19A F20B F21A F21B

[20261230T192407Z-cb6298f7c500](../experiments/runs/20261230T192407Z-cb6298f7c500/) · [父记录 20261230T191917Z-acf1dbf64129](../experiments/runs/20261230T191917Z-acf1dbf64129/) · [冻结计划](../experiments/runs/20261230T192407Z-cb6298f7c500/plan.json) · [启动与环境](../experiments/runs/20261230T192407Z-cb6298f7c500/start.json) · [completed](../experiments/runs/20261230T192407Z-cb6298f7c500/end.json) · [engineering](../experiments/runs/20261230T192407Z-cb6298f7c500/notes/20261230T192537Z-528a85b30958.json)

**设计**　P11回退7图、同层可比41图、K25变化8/18图不足门槛。按原开发序一次取余下488，不按结果选图，封顶1000。 固定val开发序[512,1000)，不读取V4000图片。

**判据**　全齐、与已恢复544张无字节重复、仅[512,1000)才进入下一阶段。

**材料核验**　仅固定开发区最后488张，以ID筛取标注和图片。488份齐全，逐图尺寸合格，与前544张无重复字节。

### P06s42　F31A F32B

[20261230T192458Z-9980919becb5](../experiments/runs/20261230T192458Z-9980919becb5/) · [父记录 20261230T192153Z-e8dcdd7c3063](../experiments/runs/20261230T192153Z-e8dcdd7c3063/) · [冻结计划](../experiments/runs/20261230T192458Z-9980919becb5/plan.json) · [启动与环境](../experiments/runs/20261230T192458Z-9980919becb5/start.json) · [failed](../experiments/runs/20261230T192458Z-9980919becb5/end.json) · [invalid](../experiments/runs/20261230T192458Z-9980919becb5/notes/20261230T192536Z-f4592df55f8d.json)

**设计**　同图锁N25该序末步参数及5%范数，C4/错位/C5，42另测局部、图均值、真实/错位邻域及同一真实参数打乱、均值替换。 E256 = COCO val2017 固定序 [256,512)。

**判据**　≥128张含小目标。三序均AP75和AP小高于两对照、AP小75配对区间全正削弱无定位；三序均低且全负支持局部劣势。局部SD<.001且邻域>.005并AP小胜局部、同参打乱与均值区间均正支持F32B；两者均低且不胜削弱充分性。

**排除**　首图输出以槽为首轴，被误作分支轴，严格zip检查阻断。原始行均无效。关联P06s42R只交换轴并断言形状。

### P06s42R　F31A F32B

[20261230T192539Z-b64478b4bbb2](../experiments/runs/20261230T192539Z-b64478b4bbb2/) · [父记录 20261230T192458Z-9980919becb5](../experiments/runs/20261230T192458Z-9980919becb5/) · [冻结计划](../experiments/runs/20261230T192539Z-b64478b4bbb2/plan.json) · [启动与环境](../experiments/runs/20261230T192539Z-b64478b4bbb2/start.json) · [completed](../experiments/runs/20261230T192539Z-b64478b4bbb2/end.json) · [inconclusive](../experiments/runs/20261230T192539Z-b64478b4bbb2/notes/20261230T193711Z-f38fb94cc33a.json)

**设计**　同图锁N25该序末步参数及5%范数，C4/错位/C5，42另测局部、图均值、真实/错位邻域及同一真实参数打乱、均值替换。 E256 = COCO val2017 固定序 [256,512)。

**判据**　≥128张含小目标。三序均AP75和AP小高于两对照、AP小75配对区间全正削弱无定位；三序均低且全负支持局部劣势。局部SD<.001且邻域>.005并AP小胜局部、同参打乱与均值区间均正支持F32B；两者均低且不胜削弱充分性。

**条件对照**　142张含小目标。42序对齐、错位、等宽AP75为33.252、33.415、32.696。邻域门SD .002494低于.005，AP小6.762，未胜局部6.766，仍需更强描述量。

### P05　F49A

[20261230T192836Z-36afca3671d1](../experiments/runs/20261230T192836Z-36afca3671d1/) · [父记录 20261230T191007Z-6b450b338d30](../experiments/runs/20261230T191007Z-6b450b338d30/) · [冻结计划](../experiments/runs/20261230T192836Z-36afca3671d1/plan.json) · [启动与环境](../experiments/runs/20261230T192836Z-36afca3671d1/start.json) · [completed](../experiments/runs/20261230T192836Z-36afca3671d1/end.json) · [inconclusive](../experiments/runs/20261230T192836Z-36afca3671d1/notes/20261230T193711Z-fc141b3d80bc.json)

**设计**　RT原640方形预处理，N28阈值6061。前300、全局100、各类首个保底再填满100。 E256 = COCO val2017 固定序 [256,512)。

**判据**　至少20损失图且低频占损失过半、份额差区间全正、保底低频净差全正支持低频富集；20图且份额差全负削弱。仅检验富集，不否认个例。

**条件对照**　47图丢79，其中低频13。低频份额差区间−.119至+.076，保底低频净差−1，未检出富集。进一步区分跨类淘汰与换配。

### P13　Q04A Q04B

[20261230T193417Z-5eb655504d85](../experiments/runs/20261230T193417Z-5eb655504d85/) · [父记录 20261230T192836Z-36afca3671d1](../experiments/runs/20261230T192836Z-36afca3671d1/) · [冻结计划](../experiments/runs/20261230T193417Z-5eb655504d85/plan.json) · [启动与环境](../experiments/runs/20261230T193417Z-5eb655504d85/start.json) · [completed](../experiments/runs/20261230T193417Z-5eb655504d85/end.json) · [inconclusive](../experiments/runs/20261230T193417Z-5eb655504d85/notes/20261230T193711Z-60c06baf74c0.json)

**设计**　同一E256上对R50和RT均先按分数留50/100，再同类NMS关/.7/.5，真值密度10分层。 E256 = COCO val2017 固定序 [256,512)。

**判据**　局部两模型变化符号随阈值或上限交叉且AP差绝对值≥.1才支持设置敏感。训练监督未交换，不能判原文配方。

**条件对照**　前100时 DETR AP 48.740→48.605/47.903，RT 57.152→56.979/56.570，前50也同降。无原生监督交换。

### P07　F23B

[20261230T193450Z-111e4c639d5d](../experiments/runs/20261230T193450Z-111e4c639d5d/) · [父记录 20261230T191045Z-24595d6abc30](../experiments/runs/20261230T191045Z-24595d6abc30/) · [冻结计划](../experiments/runs/20261230T193450Z-111e4c639d5d/plan.json) · [启动与环境](../experiments/runs/20261230T193450Z-111e4c639d5d/start.json) · [completed](../experiments/runs/20261230T193450Z-111e4c639d5d/end.json) · [inconclusive](../experiments/runs/20261230T193450Z-111e4c639d5d/notes/20261230T193712Z-4847af44fe6d.json)

**设计**　前三层固定；4/5/6层各单独将真实同槽方向与同槽范数做2×2置换。 E前64图。

**判据**　至少两层换方向比完整低≥1点且方向减范数AP区间全负，支持方向损伤更大；反向对称削弱。

**条件对照**　4/5/6层方向减幅度 AP 差+0.384、−0.080、+0.106，区间均跨零。4层联合损伤6.317点，需另看非加性。

### P10　F30A F30B

[20261230T193535Z-5fc4f9d86a39](../experiments/runs/20261230T193535Z-5fc4f9d86a39/) · [父记录 20261230T191045Z-24595d6abc30](../experiments/runs/20261230T191045Z-24595d6abc30/) · [冻结计划](../experiments/runs/20261230T193535Z-5fc4f9d86a39/plan.json) · [启动与环境](../experiments/runs/20261230T193535Z-5fc4f9d86a39/start.json) · [completed](../experiments/runs/20261230T193535Z-5fc4f9d86a39/end.json) · [inconclusive](../experiments/runs/20261230T193535Z-5fc4f9d86a39/notes/20261230T194006Z-489db9ec9d0a.json)

**设计**　缓存编码器输入，无IO。首层裁尾至4倍数，同token全段、1:3、1:1顺序及等半批并行；预热后两顺序各5次。 E前12图，3线程，共享主机。

**判据**　两顺序各≥10/12图等半<不等<整段支持首层局部计算趋势；同平方和批与序在两顺序均≥10/12同向且中位差>整段耗时10%支持形状敏感。不判原整机主因。

**条件对照**　P22汇总，平方和顺序8/12、4/12，未达门槛；等长分段并批在两顺序均12/12更快。首层对执行形状敏感，不能外推整机。

### P20　F49A

[20261230T193626Z-551b46f342c1](../experiments/runs/20261230T193626Z-551b46f342c1/) · [父记录 20261230T192836Z-36afca3671d1](../experiments/runs/20261230T192836Z-36afca3671d1/) · [冻结计划](../experiments/runs/20261230T193626Z-551b46f342c1/plan.json) · [启动与环境](../experiments/runs/20261230T193626Z-551b46f342c1/start.json) · [failed](../experiments/runs/20261230T193626Z-551b46f342c1/end.json) · [invalid](../experiments/runs/20261230T193626Z-551b46f342c1/notes/20261230T193710Z-4d13211f350b.json)

**设计**　同一E256，逐类100对全局100，分开统计最大匹配换配和首个同类合格框本身跌出。只重放输出。 E256 = COCO val2017 固定序 [256,512)。

**判据**　逐类COCO AP须与P05完整列表相同。首合格全局名次>100且类内≤100才是跨类淘汰个案。少于20张低频事件图不判群体；不改变P05富集判据。

**排除**　预留扩样标记误用了P20，循环取512条而预测来自E256，首图404678应为194724，已写256行全排除。越过256时缺压缩块失败，未触及V4000。P20R显式核对原事件图号后重新配对。

### P20R　F49A

[20261230T193715Z-db666765c785](../experiments/runs/20261230T193715Z-db666765c785/) · [父记录 20261230T193626Z-551b46f342c1](../experiments/runs/20261230T193626Z-551b46f342c1/) · [冻结计划](../experiments/runs/20261230T193715Z-db666765c785/plan.json) · [启动与环境](../experiments/runs/20261230T193715Z-db666765c785/start.json) · [completed](../experiments/runs/20261230T193715Z-db666765c785/end.json) · [inconclusive](../experiments/runs/20261230T193715Z-db666765c785/notes/20261230T194007Z-f2d652ead2c1.json)

**设计**　同一E256，逐类100对全局100，分开统计最大匹配换配和首个同类合格框本身跌出。只重放输出。 E256 = COCO val2017 固定序 [256,512)。

**判据**　逐类COCO AP须与P05完整列表相同。首合格全局名次>100且类内≤100才是跨类淘汰个案。少于20张低频事件图不判群体；不改变P05富集判据。

**条件对照**　逐类100的官方AP与完整列表相同。79项中恢复73，含全部13个低频，首个合格框都被跨类截断。低频事件仅10图，需另段核对。

### P08s42　F24B

[20261230T193739Z-c6989cf1b20b](../experiments/runs/20261230T193739Z-c6989cf1b20b/) · [父记录 20261230T191045Z-24595d6abc30](../experiments/runs/20261230T191045Z-24595d6abc30/) · [冻结计划](../experiments/runs/20261230T193739Z-c6989cf1b20b/plan.json) · [启动与环境](../experiments/runs/20261230T193739Z-c6989cf1b20b/start.json) · [completed](../experiments/runs/20261230T193739Z-c6989cf1b20b/end.json) · [inconclusive](../experiments/runs/20261230T193739Z-c6989cf1b20b/notes/20261230T194326Z-857d2d72fcfc.json)

**设计**　4–6层单头全部QKV行清零、8头各4行清零（等量12.5%）及原30%元素掩码，层随机流种子+层偏移。 E前128图。

**判据**　至少两种子原30%保留<95%或AP降>1，或等量两臂AP变号且一臂区间离零支持掩码敏感；三种子所有臂保留≥95%且AP变化绝对值≤1，削弱偶然掩码强版本。单一模型不能判训练种子。

**条件对照**　42原30%降0.745点，强命中保留557/564，单头和分散均小降，待合看三个种子。

### P22　F23B F30A F30B

[20261230T193826Z-6af402ecc4fc](../experiments/runs/20261230T193826Z-6af402ecc4fc/) · [父记录 20261230T193450Z-111e4c639d5d](../experiments/runs/20261230T193450Z-111e4c639d5d/) · [冻结计划](../experiments/runs/20261230T193826Z-6af402ecc4fc/plan.json) · [启动与环境](../experiments/runs/20261230T193826Z-6af402ecc4fc/start.json) · [completed](../experiments/runs/20261230T193826Z-6af402ecc4fc/end.json) · [inconclusive](../experiments/runs/20261230T193826Z-6af402ecc4fc/notes/20261230T194007Z-76469bef1c53.json)

**设计**　P07后观察到双换与单换不同，按原重抽编号计算二阶差；P10按顺序汇总原定时比。 E前64及前12，复用重抽，事后交互。

**判据**　AP交互区间不含零只记非加性，不据此改写F23B；按P10原10/12及10%门槛，仅限首层。

**条件对照**　第4层双换AP交互−5.216 [−6.563,−2.468]，事后发现。P10并批相对逐段中位差为整段时间−0.451、−0.402，均超10%门槛。

### P08s137　F24B

[20261230T193842Z-d47d0e0754f0](../experiments/runs/20261230T193842Z-d47d0e0754f0/) · [父记录 20261230T191045Z-24595d6abc30](../experiments/runs/20261230T191045Z-24595d6abc30/) · [冻结计划](../experiments/runs/20261230T193842Z-d47d0e0754f0/plan.json) · [启动与环境](../experiments/runs/20261230T193842Z-d47d0e0754f0/start.json) · [completed](../experiments/runs/20261230T193842Z-d47d0e0754f0/end.json) · [inconclusive](../experiments/runs/20261230T193842Z-d47d0e0754f0/notes/20261230T194326Z-f40397509c34.json)

**设计**　4–6层单头全部QKV行清零、8头各4行清零（等量12.5%）及原30%元素掩码，层随机流种子+层偏移。 E前128图。

**判据**　至少两种子原30%保留<95%或AP降>1，或等量两臂AP变号且一臂区间离零支持掩码敏感；三种子所有臂保留≥95%且AP变化绝对值≤1，削弱偶然掩码强版本。单一模型不能判训练种子。

**条件对照**　137原30%降1.178点，强命中保留557/564，单头和分散均小降。

### P08s2027　F24B

[20261230T193925Z-8f7fea6e6f5d](../experiments/runs/20261230T193925Z-8f7fea6e6f5d/) · [父记录 20261230T191045Z-24595d6abc30](../experiments/runs/20261230T191045Z-24595d6abc30/) · [冻结计划](../experiments/runs/20261230T193925Z-8f7fea6e6f5d/plan.json) · [启动与环境](../experiments/runs/20261230T193925Z-8f7fea6e6f5d/start.json) · [completed](../experiments/runs/20261230T193925Z-8f7fea6e6f5d/end.json) · [inconclusive](../experiments/runs/20261230T193925Z-8f7fea6e6f5d/notes/20261230T194326Z-10a18ff3c02a.json)

**设计**　4–6层单头全部QKV行清零、8头各4行清零（等量12.5%）及原30%元素掩码，层随机流种子+层偏移。 E前128图。

**判据**　至少两种子原30%保留<95%或AP降>1，或等量两臂AP变号且一臂区间离零支持掩码敏感；三种子所有臂保留≥95%且AP变化绝对值≤1，削弱偶然掩码强版本。单一模型不能判训练种子。

**条件对照**　2027原30%降0.644点，保留558/564。等量两臂异号但均跨零。仅137超过1点，三种子未达一致判据。

### P23　F23B

[20261230T194010Z-19cc8e1a2d91](../experiments/runs/20261230T194010Z-19cc8e1a2d91/) · [父记录 20261230T193450Z-111e4c639d5d](../experiments/runs/20261230T193450Z-111e4c639d5d/) · [冻结计划](../experiments/runs/20261230T194010Z-19cc8e1a2d91/plan.json) · [启动与环境](../experiments/runs/20261230T194010Z-19cc8e1a2d91/start.json) · [completed](../experiments/runs/20261230T194010Z-19cc8e1a2d91/end.json) · [inconclusive](../experiments/runs/20261230T194010Z-19cc8e1a2d91/notes/20261230T194326Z-1b6bd39dbf56.json)

**设计**　P07后提出非加性，取未作向量干预的后64份P03前缀。相同方向×幅度四格配对。 E[64,128) 与P07分离，均为开发图。

**判据**　第4层双换−只换方向−只换幅度+完整，区间全负才支持额外损伤。方向主效应仍用P07原判据。P03原图与其他对照有复用。

**条件对照**　后64图第4层AP交互−4.936 [−5.568,−1.755]。支持同换额外损伤，三层方向减幅度区间均跨零，仍不能将损伤主要归因于方向。

### P09　F25B

[20261230T194101Z-99227e4a053f](../experiments/runs/20261230T194101Z-99227e4a053f/) · [父记录 20261230T191045Z-24595d6abc30](../experiments/runs/20261230T191045Z-24595d6abc30/) · [冻结计划](../experiments/runs/20261230T194101Z-99227e4a053f/plan.json) · [启动与环境](../experiments/runs/20261230T194101Z-99227e4a053f/start.json) · [completed](../experiments/runs/20261230T194101Z-99227e4a053f/end.json) · [inconclusive](../experiments/runs/20261230T194101Z-99227e4a053f/notes/20261230T200205Z-46d28058305a.json)

**设计**　按N38等30%预算、核心与近邻各更新2次、末层相同。交叉远端两安慰组身份，有效日程相同复用。 E前64图。

**判据**　四个差均正且平均>1 AP、小目标净增支持，反向削弱；部分变号不判断。核心为空无信息。

**条件对照**　固定层预算，同步减异步的四项AP差−0.573、−0.626、+0.509、+0.659，均跨零。小目标差−2、−4、+1、+4，符号随相位改变。后续需在固定相位内换邻域。

### P18　F03A F08A F15A F15B F17B F19A F20B F21A F21B Q15A

[20261230T194329Z-4a9a5551f666](../experiments/runs/20261230T194329Z-4a9a5551f666/) · [父记录 20261230T192407Z-cb6298f7c500](../experiments/runs/20261230T192407Z-cb6298f7c500/) · [冻结计划](../experiments/runs/20261230T194329Z-4a9a5551f666/plan.json) · [启动与环境](../experiments/runs/20261230T194329Z-4a9a5551f666/start.json) · [completed](../experiments/runs/20261230T194329Z-4a9a5551f666/end.json) · [engineering](../experiments/runs/20261230T194329Z-4a9a5551f666/notes/20261230T200206Z-78cfc6c40c8c.json)

**设计**　只前向H488，沿用P03候选与配额六臂，同一模型与输入尺寸。只存六层和配额臂，前缀干预不扩样。 原开发序[512,1000) H488。

**判据**　只接受488张完整，数值有限，追加方向判据同P11，分开报扩样端点。

**材料核验**　已存H488的六层百槽和六种预算结果。图号沿用冻结开发序512至999，另段重放检验，合并仅探索。

### P19　F03A F08A F15A F15B F17B F19A F20B F21A F21B Q15A

[20261230T195928Z-63850f4ebd75](../experiments/runs/20261230T195928Z-63850f4ebd75/) · [父记录 20261230T194329Z-4a9a5551f666](../experiments/runs/20261230T194329Z-4a9a5551f666/) · [冻结计划](../experiments/runs/20261230T195928Z-63850f4ebd75/plan.json) · [启动与环境](../experiments/runs/20261230T195928Z-63850f4ebd75/start.json) · [completed](../experiments/runs/20261230T195928Z-63850f4ebd75/end.json) · [inconclusive](../experiments/runs/20261230T195928Z-63850f4ebd75/notes/20261230T200206Z-acb92b275118.json)

**设计**　开发尾段488独立报告；另按原定义把P11已有几何回退、内区面积、近邻和冗余与本段共744图作描述合并。高低冗余按各段中位去并列。 H488，另列E256+H488，旧D256不纳入。。

**判据**　F03原槽首次跌破时仍有同类替补占比区间高于一半且20图才支持先后，低于一半削弱。F08面积>1占比高于一半且扩减缩IoU区间均正支持，均反向削弱。F15密度3档及与人/横幅交叉，共同层双向标准化，两个划分均≥1000有效重抽且均差缩半支持A、均全正支持B。F17同图可比≥100图且非零≥20，近邻风险差区间正支持、负削弱。F19去中位并列K25两组均≥20变化图，组差区间正支持、负削弱。F20新增IoU<.6过半且严格净差区间全负且AP75下降大于AP50支持；反向且低质占比区间低于半削弱。F21A严格覆盖与AP交互区间均正且高额覆盖净增支持。B仅AP区间正且几何不增、留一类反号支持。Q15仅局部计数诊断。 前段未达事件门槛者，合并结果仅为探索性，方向与H488冲突不判。

**条件对照**　24图26次回退仅1次同类替补，区间0–0.125，削弱先失效后失替补。超额误报0.256经四种标准化仍正，共用P128。面积占比下限0.49884。近邻与K25区间含零。新增低质32/87，严格净增38但AP75降幅更大。四格AP交互+0.306跨零。合并仅探索。

### P06s137　F31A

[20261230T200022Z-1ee5c5e1dcdd](../experiments/runs/20261230T200022Z-1ee5c5e1dcdd/) · [父记录 20261230T192153Z-e8dcdd7c3063](../experiments/runs/20261230T192153Z-e8dcdd7c3063/) · [冻结计划](../experiments/runs/20261230T200022Z-1ee5c5e1dcdd/plan.json) · [启动与环境](../experiments/runs/20261230T200022Z-1ee5c5e1dcdd/start.json) · [completed](../experiments/runs/20261230T200022Z-1ee5c5e1dcdd/end.json) · [inconclusive](../experiments/runs/20261230T200022Z-1ee5c5e1dcdd/notes/20261230T200206Z-069ff49b00fa.json)

**设计**　同图锁N25该序末步参数及5%范数，C4/错位/C5，42另测局部、图均值、真实/错位邻域及同一真实参数打乱、均值替换。 E256 = COCO val2017 固定序 [256,512)。

**判据**　≥128张含小目标。三序均AP75和AP小高于两对照、AP小75配对区间全正削弱无定位；三序均低且全负支持局部劣势。局部SD<.001且邻域>.005并AP小胜局部、同参打乱与均值区间均正支持F32B；两者均低且不胜削弱充分性。

**条件对照**　第137号排列下对齐C4、错位C4和等宽C5的AP小75依次5.985、3.880、5.288。对齐减两对照区间都触及零。待三序合看。

### P24　F49A

[20261230T200210Z-9b9a3e5fa064](../experiments/runs/20261230T200210Z-9b9a3e5fa064/) · [父记录 20261230T193715Z-db666765c785](../experiments/runs/20261230T193715Z-db666765c785/) · [冻结计划](../experiments/runs/20261230T200210Z-9b9a3e5fa064/plan.json) · [启动与环境](../experiments/runs/20261230T200210Z-9b9a3e5fa064/start.json) · [completed](../experiments/runs/20261230T200210Z-9b9a3e5fa064/end.json) · [inconclusive](../experiments/runs/20261230T200210Z-9b9a3e5fa064/notes/20261231T000649Z-badbdad9d8f6.json)

**设计**　P20R仅10张低频截断图。对H488补原RT前300、逐类100、全局100和保底100。对所有丢失低频GT查首个同类合格框的全局与类内名次且须由逐类100实际找回。 H488，另列E与H共744图。

**判据**　仅判直接淘汰是否存在稳定局部证据。E+H至少20张直接低频损失图，且两段各自直接比例区间下限>0.5，支持受损低频目标中跨类截断常见。H若少于20张事件图只能判合并样本。是否低频富集仍按P05标准，二者不得互换。

**条件对照**　H488有18图18项低频直接截断，E+H有28图31项。两段直接比例下限均为1，支持合并组直接跨类损失。H份额差−0.077至+0.050，保底低频净差0，不能判富集。下一步固定全局100与同替换数。

### P06s2027　F31A

[20261230T201248Z-cff1056f18ad](../experiments/runs/20261230T201248Z-cff1056f18ad/) · [父记录 20261230T192153Z-e8dcdd7c3063](../experiments/runs/20261230T192153Z-e8dcdd7c3063/) · [冻结计划](../experiments/runs/20261230T201248Z-cff1056f18ad/plan.json) · [启动与环境](../experiments/runs/20261230T201248Z-cff1056f18ad/start.json) · [completed](../experiments/runs/20261230T201248Z-cff1056f18ad/end.json) · [inconclusive](../experiments/runs/20261230T201248Z-cff1056f18ad/notes/20261231T000650Z-891c3c45bb58.json)

**设计**　同图锁N25该序末步参数及5%范数，C4/错位/C5，42另测局部、图均值、真实/错位邻域及同一真实参数打乱、均值替换。 E256 = COCO val2017 固定序 [256,512)。

**判据**　≥128张含小目标。三序均AP75和AP小高于两对照、AP小75配对区间全正削弱无定位；三序均低且全负支持局部劣势。局部SD<.001且邻域>.005并AP小胜局部、同参打乱与均值区间均正支持F32B；两者均低且不胜削弱充分性。

**条件对照**　2027对齐、错位、等宽AP小75为5.650、3.742、5.292，对齐减两者区间仍跨零，且AP小低于两者。三排列未过联合判据，冻结网格不外推。

### P12　Q14A

[20261230T201412Z-efd879999742](../experiments/runs/20261230T201412Z-efd879999742/) · [父记录 20261230T191045Z-24595d6abc30](../experiments/runs/20261230T191045Z-24595d6abc30/) · [冻结计划](../experiments/runs/20261230T201412Z-efd879999742/plan.json) · [启动与环境](../experiments/runs/20261230T201412Z-efd879999742/start.json) · [completed](../experiments/runs/20261230T201412Z-efd879999742/end.json) · [inconclusive](../experiments/runs/20261230T201412Z-efd879999742/notes/20261231T000650Z-6a0ed15f6b92.json)

**设计**　E前64图，取5/9四角完整普通目标最多窗。整图/真实裁窗 × 原像素及5/9像素。整图高档复用P03，均还原原图。 E前64图。

**判据**　两视野提高像素时两档命中区间均正，且高像素整图不低于同像素窗才支持局部像素替代；反向削弱。每个主比较≥20事件图；特权选窗且未换训练尺度。

**条件对照**　固定234个完整目标，两视野像素提高时分别多命中29、24个，严格多23、37个。宽松差异均仅19图，高像素视野差异15图。需无重叠另一组图，不能据此断言整图可替代。

### P14　Q10A Q10B Q24A Q24B

[20261230T201546Z-5c5a8514f35a](../experiments/runs/20261230T201546Z-5c5a8514f35a/) · [父记录 20261230T024213Z-de1daf4d6a9b](../experiments/runs/20261230T024213Z-de1daf4d6a9b/) · [冻结计划](../experiments/runs/20261230T201546Z-5c5a8514f35a/plan.json) · [启动与环境](../experiments/runs/20261230T201546Z-5c5a8514f35a/start.json) · [completed](../experiments/runs/20261230T201546Z-5c5a8514f35a/end.json) · [engineering](../experiments/runs/20261230T201546Z-5c5a8514f35a/notes/20261231T000650Z-25d1faffd063.json)

**设计**　按N19R与N20原存事件逐图解码，核对散列，禁止以失败的单线程版本代替。 T128、P128，教师仅T128。

**判据**　256+128均通过才启用。

**材料核验**　逐件核对已接受的N19R网格256个与N20教师状态128个，完全一致。仅作冻结训练材料，不引入新图。

### P14k3　Q24A Q24B

[20261230T201601Z-35357d226e7b](../experiments/runs/20261230T201601Z-35357d226e7b/) · [父记录 20261230T201546Z-5c5a8514f35a](../experiments/runs/20261230T201546Z-5c5a8514f35a/) · [冻结计划](../experiments/runs/20261230T201601Z-35357d226e7b/plan.json) · [启动与环境](../experiments/runs/20261230T201601Z-35357d226e7b/start.json) · [completed](../experiments/runs/20261230T201601Z-35357d226e7b/end.json) · [inconclusive](../experiments/runs/20261230T201601Z-35357d226e7b/notes/20261231T000650Z-fe4042bc25cb.json)

**设计**　原massK1/5两侧补守恒k=3，固定100槽与正负总权重，密集图上限99//目标数。冻结头偏置32步。 T128训练、P128回放。

**判据**　k1→3增加覆盖后5、8增量归零且重复仍增加才支持本地平台；等权下不单调只能排除数量完全决定，不等同原生辅助分支。

**条件对照**　k3固定正负总权，偏置头P128覆盖613，AP42.549，重复1962。与原两档及k8逐图比较，不将短程偏置解释为原生训练。

### P14k8　Q24A Q24B

[20261230T201618Z-3a086613478d](../experiments/runs/20261230T201618Z-3a086613478d/) · [父记录 20261230T201546Z-5c5a8514f35a](../experiments/runs/20261230T201546Z-5c5a8514f35a/) · [冻结计划](../experiments/runs/20261230T201618Z-3a086613478d/plan.json) · [启动与环境](../experiments/runs/20261230T201618Z-3a086613478d/start.json) · [completed](../experiments/runs/20261230T201618Z-3a086613478d/end.json) · [inconclusive](../experiments/runs/20261230T201618Z-3a086613478d/notes/20261231T000651Z-0558bc04fbd3.json)

**设计**　原massK1/5两侧补守恒k=8，固定100槽与正负总权重，密集图上限99//目标数。冻结头偏置32步。 T128训练、P128回放。

**判据**　k1→3增加覆盖后5、8增量归零且重复仍增加才支持本地平台；等权下不单调只能排除数量完全决定，不等同原生辅助分支。

**条件对照**　k8偏置头P128覆盖616，AP42.109，重复1962，待逐图核验权重守恒及上限。

### P21　Q24A Q24B

[20261230T201638Z-87e2f8b99ab1](../experiments/runs/20261230T201638Z-87e2f8b99ab1/) · [父记录 20261230T201618Z-3a086613478d](../experiments/runs/20261230T201618Z-3a086613478d/) · [冻结计划](../experiments/runs/20261230T201638Z-87e2f8b99ab1/plan.json) · [启动与环境](../experiments/runs/20261230T201638Z-87e2f8b99ab1/start.json) · [completed](../experiments/runs/20261230T201638Z-87e2f8b99ab1/end.json) · [inconclusive](../experiments/runs/20261230T201638Z-87e2f8b99ab1/notes/20261231T000651Z-e7c17a859d2a.json)

**设计**　同一P128对齐k1/3/5/8的目标增减和冗余，核对正负总权与真实倍率上限。 原训练T128、探针P128。

**判据**　1→3覆盖区间全正，之后覆盖净增为零且重复仍增才支持局部平台。否则保留未决。

**条件对照**　k1/3/5/8权重守恒，覆盖613/613/613/616，变化图10/7/5，均未达门槛。k8有24张训练图受上限约束。需要原主辅两路与实际分配。

### P15s137neck　Q10A Q10B

[20261230T201655Z-ba020e72c044](../experiments/runs/20261230T201655Z-ba020e72c044/) · [父记录 20261230T201546Z-5c5a8514f35a](../experiments/runs/20261230T201546Z-5c5a8514f35a/) · [冻结计划](../experiments/runs/20261230T201655Z-ba020e72c044/plan.json) · [启动与环境](../experiments/runs/20261230T201655Z-ba020e72c044/start.json) · [completed](../experiments/runs/20261230T201655Z-ba020e72c044/end.json) · [inconclusive](../experiments/runs/20261230T201655Z-ba020e72c044/notes/20261231T000651Z-16f390a8de20.json)

**设计**　在N26原冻结适配器上改训练排列，单位置辅助范数仍匹配同状态双处。neck T128训练、P128回放。

**判据**　三种排列双处均超两单处0.1 AP才削弱局部纯范数版本。不涉及原生教师接入和容量归因。

**条件对照**　137颈部单处匹配双处梯度范数，AP41.916。与同排列另两臂一起读，不外推至原生网络。

### P15s137encoder　Q10A Q10B

[20261230T201811Z-b878aeb61d9e](../experiments/runs/20261230T201811Z-b878aeb61d9e/) · [父记录 20261230T201546Z-5c5a8514f35a](../experiments/runs/20261230T201546Z-5c5a8514f35a/) · [冻结计划](../experiments/runs/20261230T201811Z-b878aeb61d9e/plan.json) · [启动与环境](../experiments/runs/20261230T201811Z-b878aeb61d9e/start.json) · [completed](../experiments/runs/20261230T201811Z-b878aeb61d9e/end.json) · [inconclusive](../experiments/runs/20261230T201811Z-b878aeb61d9e/notes/20261231T000651Z-33276d26a66f.json)

**设计**　在N26原冻结适配器上改训练排列，单位置辅助范数仍匹配同状态双处。encoder T128训练、P128回放。

**判据**　三种排列双处均超两单处0.1 AP才削弱局部纯范数版本。不涉及原生教师接入和容量归因。

**条件对照**　137编码器单处匹配范数，AP41.983，待双处比较。

### P15s137both　Q10A Q10B

[20261230T201930Z-d6a676142c00](../experiments/runs/20261230T201930Z-d6a676142c00/) · [父记录 20261230T201546Z-5c5a8514f35a](../experiments/runs/20261230T201546Z-5c5a8514f35a/) · [冻结计划](../experiments/runs/20261230T201930Z-d6a676142c00/plan.json) · [启动与环境](../experiments/runs/20261230T201930Z-d6a676142c00/start.json) · [completed](../experiments/runs/20261230T201930Z-d6a676142c00/end.json) · [inconclusive](../experiments/runs/20261230T201930Z-d6a676142c00/notes/20261231T000652Z-b6019e1aad9e.json)

**设计**　在N26原冻结适配器上改训练排列，单位置辅助范数仍匹配同状态双处。both T128训练、P128回放。

**判据**　三种排列双处均超两单处0.1 AP才削弱局部纯范数版本。不涉及原生教师接入和容量归因。

**条件对照**　137双处AP41.986，比两个单处分别高0.070和0.003点，均未达0.1。三排列稳定优势判据已不满足。

### P15s2027neck　Q10A Q10B

[20261230T202046Z-f4a0c06a0868](../experiments/runs/20261230T202046Z-f4a0c06a0868/) · [父记录 20261230T201546Z-5c5a8514f35a](../experiments/runs/20261230T201546Z-5c5a8514f35a/) · [冻结计划](../experiments/runs/20261230T202046Z-f4a0c06a0868/plan.json) · [启动与环境](../experiments/runs/20261230T202046Z-f4a0c06a0868/start.json) · [completed](../experiments/runs/20261230T202046Z-f4a0c06a0868/end.json) · [inconclusive](../experiments/runs/20261230T202046Z-f4a0c06a0868/notes/20261231T000652Z-b5972e921e1d.json)

**设计**　在N26原冻结适配器上改训练排列，单位置辅助范数仍匹配同状态双处。neck T128训练、P128回放。

**判据**　三种排列双处均超两单处0.1 AP才削弱局部纯范数版本。不涉及原生教师接入和容量归因。

**条件对照**　2027颈部单处匹配范数，AP42.284，待同排列两臂。

### P15s2027encoder　Q10A Q10B

[20261230T202155Z-e93d57387487](../experiments/runs/20261230T202155Z-e93d57387487/) · [父记录 20261230T201546Z-5c5a8514f35a](../experiments/runs/20261230T201546Z-5c5a8514f35a/) · [冻结计划](../experiments/runs/20261230T202155Z-e93d57387487/plan.json) · [启动与环境](../experiments/runs/20261230T202155Z-e93d57387487/start.json) · [completed](../experiments/runs/20261230T202155Z-e93d57387487/end.json) · [inconclusive](../experiments/runs/20261230T202155Z-e93d57387487/notes/20261231T000652Z-545765e8f53a.json)

**设计**　在N26原冻结适配器上改训练排列，单位置辅助范数仍匹配同状态双处。encoder T128训练、P128回放。

**判据**　三种排列双处均超两单处0.1 AP才削弱局部纯范数版本。不涉及原生教师接入和容量归因。

**条件对照**　2027编码器单处匹配范数，AP42.273，待同排列双处。

### P15s2027both　Q10A Q10B

[20261230T202319Z-a45d780229f9](../experiments/runs/20261230T202319Z-a45d780229f9/) · [父记录 20261230T201546Z-5c5a8514f35a](../experiments/runs/20261230T201546Z-5c5a8514f35a/) · [冻结计划](../experiments/runs/20261230T202319Z-a45d780229f9/plan.json) · [启动与环境](../experiments/runs/20261230T202319Z-a45d780229f9/start.json) · [completed](../experiments/runs/20261230T202319Z-a45d780229f9/end.json) · [inconclusive](../experiments/runs/20261230T202319Z-a45d780229f9/notes/20261231T000652Z-84ab3337a8c6.json)

**设计**　在N26原冻结适配器上改训练排列，单位置辅助范数仍匹配同状态双处。both T128训练、P128回放。

**判据**　三种排列双处均超两单处0.1 AP才削弱局部纯范数版本。不涉及原生教师接入和容量归因。

**条件对照**　2027双处AP42.201，低于匹配两单处。原42正向未跨排列复现，说明冻结探针对顺序敏感，需同架构容量与范数交叉。

### P25E　F20B F21A F21B

[20261231T000655Z-93fa89cd8347](../experiments/runs/20261231T000655Z-93fa89cd8347/) · [父记录 20261230T191917Z-acf1dbf64129](../experiments/runs/20261230T191917Z-acf1dbf64129/) · [冻结计划](../experiments/runs/20261231T000655Z-93fa89cd8347/plan.json) · [启动与环境](../experiments/runs/20261231T000655Z-93fa89cd8347/start.json) · [completed](../experiments/runs/20261231T000655Z-93fa89cd8347/end.json) · [inconclusive](../experiments/runs/20261231T000655Z-93fa89cd8347/notes/20261231T001142Z-c1696f2225fe.json)

**设计**　事后同图分解。按P11或P19动态名单保留新进槽，交集槽先用固定50时预测，再分别换上动态框和动态分数及类别。两种次序与末端均保留。 E256，不混组。沿用原名额。。

**判据**　仅定位AP75相对AP50降幅来自哪一环。两顺序换框对差值的区间均负且两段同向才支持局部框路径。分数加标签同理。无法代替F20或F21原联合判据。两端原AP差异达1e-6即停。

**条件对照**　E256同名单交集槽两种顺序换框，AP75相对AP50的差额为+0.321、+0.295，区间均跨零。单换类别和分数为−0.300、−0.326，均跨零。原配额两端复核通过。

### P25H　F20B F21A F21B

[20261231T000726Z-ab43296df2b4](../experiments/runs/20261231T000726Z-ab43296df2b4/) · [父记录 20261230T195928Z-63850f4ebd75](../experiments/runs/20261230T195928Z-63850f4ebd75/) · [冻结计划](../experiments/runs/20261231T000726Z-ab43296df2b4/plan.json) · [启动与环境](../experiments/runs/20261231T000726Z-ab43296df2b4/start.json) · [completed](../experiments/runs/20261231T000726Z-ab43296df2b4/end.json) · [inconclusive](../experiments/runs/20261231T000726Z-ab43296df2b4/notes/20261231T001142Z-9292ffa469db.json)

**设计**　事后同图分解。按P11或P19动态名单保留新进槽，交集槽先用固定50时预测，再分别换上动态框和动态分数及类别。两种次序与末端均保留。 H488，不混组。沿用原名额。。

**判据**　仅定位AP75相对AP50降幅来自哪一环。两顺序换框对差值的区间均负且两段同向才支持局部框路径。分数加标签同理。无法代替F20或F21原联合判据。两端原AP差异达1e-6即停。

**条件对照**　H488仅换框的差额−0.215、−0.266，只有后换时区间全负，与E方向相反。类别分数差额−0.011、−0.062，均跨零。未找到稳定归因，停止用原图微调规则。

### P26　F23B

[20261231T000808Z-5cf1ec53df2e](../experiments/runs/20261231T000808Z-5cf1ec53df2e/) · [父记录 20261230T194010Z-19cc8e1a2d91](../experiments/runs/20261230T194010Z-19cc8e1a2d91/) · [冻结计划](../experiments/runs/20261231T000808Z-5cf1ec53df2e/plan.json) · [启动与环境](../experiments/runs/20261231T000808Z-5cf1ec53df2e/start.json) · [completed](../experiments/runs/20261231T000808Z-5cf1ec53df2e/end.json) · [inconclusive](../experiments/runs/20261231T000808Z-5cf1ec53df2e/notes/20261231T001142Z-9a393c335d6c.json)

**设计**　对P07和P23原128图同槽做第4层真实方向球面中点与范数算术中点，补9格中的5格，四个端点用已存结果。 E前128，合并计算仅为重复图探查。

**判据**　半程×半程交互区间全负才支持联合损伤延续至中点；任一项换成半程后另一项全程时另列。单换方向减幅度区间全负才支持单层方向主导。事后重复图，不更改跨层判据。

**条件对照**　同128图全换交互−6.148，中点组合−0.034 [−0.500,+0.323]，两种半程与全程搭配也均跨零。强交互依赖极端干预，方向或幅度单因仍未分开。

### P12B　Q14A

[20261231T000903Z-f769ee3a8dda](../experiments/runs/20261231T000903Z-f769ee3a8dda/) · [父记录 20261230T201412Z-efd879999742](../experiments/runs/20261230T201412Z-efd879999742/) · [冻结计划](../experiments/runs/20261231T000903Z-f769ee3a8dda/plan.json) · [启动与环境](../experiments/runs/20261231T000903Z-f769ee3a8dda/start.json) · [completed](../experiments/runs/20261231T000903Z-f769ee3a8dda/end.json) · [inconclusive](../experiments/runs/20261231T000903Z-f769ee3a8dda/notes/20261231T001350Z-2ed8daf48594.json)

**设计**　沿用P12真实裁窗与整图、两档目标像素，锁定5/9四角中包含完整标注最多的一个。前64事件不足，预先一次性用下一组128图，不与先前图合并。 E[64,192)，与P12图号不重叠。用过其他任务。。

**判据**　两视野提高像素的宽松与严格命中区间均正，各至少20事件图才支持局部像素路径。高像素整图减裁窗两区间下限均不负且各20事件图才支持替代。使用标注选窗，仅作机制筛查。

**条件对照**　后128图374个完整目标。整图升像素宽松/严格多31/63，真实窗多51/106，四项区间均正，支持局部像素作用。高档整图减窗−9/−14，宽松仅17事件图，替代未证实。需等像素和无标注选窗。

### P29E　F49A

[20261231T001146Z-e849beeda432](../experiments/runs/20261231T001146Z-e849beeda432/) · [父记录 20261230T192836Z-36afca3671d1](../experiments/runs/20261230T192836Z-36afca3671d1/) · [冻结计划](../experiments/runs/20261231T001146Z-e849beeda432/plan.json) · [启动与环境](../experiments/runs/20261231T001146Z-e849beeda432/start.json) · [completed](../experiments/runs/20261231T001146Z-e849beeda432/end.json) · [inconclusive](../experiments/runs/20261231T001146Z-e849beeda432/notes/20261231T001350Z-35318124fa77.json)

**设计**　在已存RT前300上固定100。对同一查询的次类，只在分数低于主类一半时从低到高删，用未入选查询的最高分首类回填。对照为原前100、尽量全去次类、等替换数移除最低分次类。无备选则留原项。 E256，一次冻结两组，不调比例。。

**判据**　两段均需总命中和AP对原前100的区间全正，至少20张命中变化图，且相对同替换数和全部去次类的AP区间均正才保留比例保护规则。简单去次类单列。低频另需20张低频变化且净差区间全正。任一不满足不得声称稳定优势。重复图，不改变F49的截断机制判定。

**条件对照**　E同额100，比例保护比原规则AP+0.017，区间−0.050至+0.111，命中−3。尽量只留主类命中−13。相对等替换数未见增益，待看H。

### P29H　F49A

[20261231T001225Z-0bff849d8151](../experiments/runs/20261231T001225Z-0bff849d8151/) · [父记录 20261230T200210Z-9b9a3e5fa064](../experiments/runs/20261230T200210Z-9b9a3e5fa064/) · [冻结计划](../experiments/runs/20261231T001225Z-0bff849d8151/plan.json) · [启动与环境](../experiments/runs/20261231T001225Z-0bff849d8151/start.json) · [completed](../experiments/runs/20261231T001225Z-0bff849d8151/end.json) · [inconclusive](../experiments/runs/20261231T001225Z-0bff849d8151/notes/20261231T001350Z-a849fcf08b6b.json)

**设计**　在已存RT前300上固定100。对同一查询的次类，只在分数低于主类一半时从低到高删，用未入选查询的最高分首类回填。对照为原前100、尽量全去次类、等替换数移除最低分次类。无备选则留原项。 H488，一次冻结两组，不调比例。。

**判据**　两段均需总命中和AP对原前100的区间全正，至少20张命中变化图，且相对同替换数和全部去次类的AP区间均正才保留比例保护规则。简单去次类单列。低频另需20张低频变化且净差区间全正。任一不满足不得声称稳定优势。重复图，不改变F49的截断机制判定。

**条件对照**　H同额100，保护规则命中−21 [−33,−10]，AP−0.125。等量对照AP高0.128。尽量只留主类损失45个净命中。两段都不满足，停止该规则。

### P30　F15A F15B

[20261231T001315Z-f9714e0d20a9](../experiments/runs/20261231T001315Z-f9714e0d20a9/) · [父记录 20261230T195928Z-63850f4ebd75](../experiments/runs/20261230T195928Z-63850f4ebd75/) · [冻结计划](../experiments/runs/20261231T001315Z-f9714e0d20a9/plan.json) · [启动与环境](../experiments/runs/20261231T001315Z-f9714e0d20a9/start.json) · [failed](../experiments/runs/20261231T001315Z-f9714e0d20a9/end.json) · [invalid](../experiments/runs/20261231T001315Z-f9714e0d20a9/notes/20261231T001351Z-6e64905fb13c.json)

**设计**　只改R50末层排序。末层分数乘sqrt((1+同槽五六层IoU)(1+第五层对末层类的概率))/2，另测仅框项、仅分数项、错位50槽及原排序。每臂仅用E第129高负槽作严格阈值，H固定读取。 E256校准→H488复核。均为开发图。。

**判据**　H误报点估计≤0.5，且相对单独两项、原分、错位的AP差区间均正，并相对原分TP差下界非负且有20变化图，才支持进入训练。仅方向有益或预算漂移则停。阈值固定后按H重抽，不以H调整。两段此前有其他用途。

**排除**　首张把六层张量的槽轴当作类别轴切片，100个槽号与91项数组维数不符，首个分数即报错。没有阈值和有效预测。P30R修正类别轴并断言形状，保留判断规则。

### P30R　F15A F15B

[20261231T001354Z-173b4318571a](../experiments/runs/20261231T001354Z-173b4318571a/) · [父记录 20261231T001315Z-f9714e0d20a9](../experiments/runs/20261231T001315Z-f9714e0d20a9/) · [冻结计划](../experiments/runs/20261231T001354Z-173b4318571a/plan.json) · [启动与环境](../experiments/runs/20261231T001354Z-173b4318571a/start.json) · [completed](../experiments/runs/20261231T001354Z-173b4318571a/end.json) · [inconclusive](../experiments/runs/20261231T001354Z-173b4318571a/notes/20261231T001507Z-357cd8c41b83.json)

**设计**　只改R50末层排序。末层分数乘sqrt((1+同槽五六层IoU)(1+第五层对末层类的概率))/2，另测仅框项、仅分数项、错位50槽及原排序。每臂仅用E第129高负槽作严格阈值，H固定读取。 E256校准→H488复核。均为开发图。。

**判据**　H误报点估计≤0.5，且相对单独两项、原分、错位的AP差区间均正，并相对原分TP差下界非负且有20变化图，才支持进入训练。仅方向有益或预算漂移则停。阈值固定后按H重抽，不以H调整。两段此前有其他用途。

**条件对照**　E各臂校准128个误报，H原排序AP42.441，联合42.410，差−0.032 [−0.306,+0.196]，阈值下TP差−1，误报207对206。联合优于错位，未超过单项及原分，停止该重排。

### P31　Q14A Q32A Q32B

[20261231T001510Z-003253f27a7f](../experiments/runs/20261231T001510Z-003253f27a7f/) · [父记录 20261231T000903Z-f769ee3a8dda](../experiments/runs/20261231T000903Z-f769ee3a8dda/) · [冻结计划](../experiments/runs/20261231T001510Z-003253f27a7f/plan.json) · [启动与环境](../experiments/runs/20261231T001510Z-003253f27a7f/start.json) · [completed](../experiments/runs/20261231T001510Z-003253f27a7f/end.json) · [inconclusive](../experiments/runs/20261231T001510Z-003253f27a7f/notes/20261231T002254Z-3f21d56311be.json)

**设计**　H前128张。以5/9整图前向选一个同像素面积的原尺度角窗。按中心归属，窗内用裁窗、窗外用整图，最多100项。主规则为分数p≥0.1的槽按p(1−p)/(1+缩小图框面积/1024)求和。对照为同阈值计数密度、依序轮换角窗、一次整图边长sqrt(2)倍低档。四窗全存供配对，决策只读低档，原高档复用P18。最后用标注选窗复核P12B，不用它选阈值和策略。 H[0,128)，与P12及P12B不重叠，用于其他开发对照。。

**判据**　主规则对等像素整图、密度、轮换三者的AP区间下限均正，小目标AP均不降且各至少20图命中变化，才值得做选窗学习。与密度同窗≥80%支持局部重合。特权诊断中两视野两阈值像素增益下界均正且各20事件图才确认局部像素作用，严格差中差下界正且20变化图才支持裁窗对倍率更敏感。不能推原模型训练机制。无第二轮调参。

**条件对照**　H前128图同像素整图AP42.393，效用窗29.755，差−12.638 [−16.832,−8.701]。与密度同窗106图，两规则差区间含零。特权选窗双视野像素增益均正，严格交互+23 [−1.025,+48]。按中心覆盖整图在当前协议下失败，用缓存检查合并损伤，不训练选窗器。

### P32　F03A F31A F32B Q10A Q10B

[20261231T002258Z-b7ebe8f9da12](../experiments/runs/20261231T002258Z-b7ebe8f9da12/) · [父记录 20261230T201546Z-5c5a8514f35a](../experiments/runs/20261230T201546Z-5c5a8514f35a/) · [冻结计划](../experiments/runs/20261231T002258Z-b7ebe8f9da12/plan.json) · [启动与环境](../experiments/runs/20261231T002258Z-b7ebe8f9da12/start.json) · [completed](../experiments/runs/20261231T002258Z-b7ebe8f9da12/end.json) · [engineering](../experiments/runs/20261231T002258Z-b7ebe8f9da12/notes/20261231T002350Z-b9c53c49d424.json)

**设计**　独立检出核验发现M/N有1480次外部路径缺失，共291个路径。只对原清单逐件复原。32张D和subset使用已有相同字节，T128与P128取原COCO图，DC5与M09按旧来源及散列。 仅原T128及P128图，历史D子集、模型与外部文件只核验身份。。

**判据**　只纳入身份匹配的外部材料。M09只比整件指纹，不读表内记录。文件不可用单报，禁止重跑旧实验。

**材料核验**　补齐291个旧路径，按原字节数和SHA逐件一致。32张开发图与训练子表复用已有文件，256张原训练及探针图、DC5权重、M09外部CSV从登记源重取。CSV只核对整件散列与Git对象身份。无模型执行，无新增验证样本。

### P33　Q14A Q32A Q32B

[20261231T002352Z-4bbb87d290d3](../experiments/runs/20261231T002352Z-4bbb87d290d3/) · [父记录 20261231T001510Z-003253f27a7f](../experiments/runs/20261231T001510Z-003253f27a7f/) · [冻结计划](../experiments/runs/20261231T002352Z-4bbb87d290d3/plan.json) · [启动与环境](../experiments/runs/20261231T002352Z-4bbb87d290d3/start.json) · [failed](../experiments/runs/20261231T002352Z-4bbb87d290d3/end.json) · [invalid](../experiments/runs/20261231T002352Z-4bbb87d290d3/notes/20261231T002433Z-722491d16727.json)

**设计**　P31按中心替换低于等像素整图12.6点。只换合并，沿用原窗与原预测。原低档加裁窗分数前100、按类NMS0.7、去掉碰到内部切边5%带的裁窗框后按类NMS0.7。对照同融合密度和轮换。逐图计4窗和不追加的最高严格命中作为此融合规则上界。 原P31 H前128图，同一预测缓存。。

**判据**　同窗保留整图且做NMS相对中心替换的AP和严格净差区间全正且至少20图严格变化才支持合并损伤。边界控制须同样超过普通NMS才支持额外收益。只有边界控制加效用选窗AP同时胜密度和等像素整图且AP小不降、20图命中变化才保留选窗学习。一次事后诊断，不再调窗、阈值和融合。

**排除**　P33首图在内部边界筛选时未跳过分数、类别两列，四列与两列坐标无法广播。前两条局部事件全排除。P33R仅纠正坐标切片，保留原四窗和门槛。

### P33R　Q14A Q32A Q32B

[20261231T002436Z-58fe737a0c05](../experiments/runs/20261231T002436Z-58fe737a0c05/) · [父记录 20261231T002352Z-4bbb87d290d3](../experiments/runs/20261231T002352Z-4bbb87d290d3/) · [冻结计划](../experiments/runs/20261231T002436Z-58fe737a0c05/plan.json) · [启动与环境](../experiments/runs/20261231T002436Z-58fe737a0c05/start.json) · [completed](../experiments/runs/20261231T002436Z-58fe737a0c05/end.json) · [inconclusive](../experiments/runs/20261231T002436Z-58fe737a0c05/notes/20261231T002550Z-a6e0feaecc02.json)

**设计**　P31按中心替换低于等像素整图12.6点。只换合并，沿用原窗与原预测。原低档加裁窗分数前100、按类NMS0.7、去掉碰到内部切边5%带的裁窗框后按类NMS0.7。对照同融合密度和轮换。逐图计4窗和不追加的最高严格命中作为此融合规则上界。 原P31 H前128图，同一预测缓存。。

**判据**　同窗保留整图且做NMS相对中心替换的AP和严格净差区间全正且至少20图严格变化才支持合并损伤。边界控制须同样超过普通NMS才支持额外收益。只有边界控制加效用选窗AP同时胜密度和等像素整图且AP小不降、20图命中变化才保留选窗学习。一次事后诊断，不再调窗、阈值和融合。

**条件对照**　同窗保留整图配按类NMS相对中心替换+9.573 AP [6.098,13.282]，严格+83 [62,104]。切边过滤比普通NMS差+0.484跨零，仍低等像素整图2.581点。四窗及不追加的逐图严格命中上界528对533，差区间−25至16。停选窗学习。

### P34　F37A

[20261231T003238Z-c1d16bbec108](../experiments/runs/20261231T003238Z-c1d16bbec108/) · [父记录 20261230T191954Z-39a58eed89f8](../experiments/runs/20261230T191954Z-39a58eed89f8/) · [冻结计划](../experiments/runs/20261231T003238Z-c1d16bbec108/plan.json) · [启动与环境](../experiments/runs/20261231T003238Z-c1d16bbec108/start.json) · [failed](../experiments/runs/20261231T003238Z-c1d16bbec108/end.json) · [invalid](../experiments/runs/20261231T003238Z-c1d16bbec108/notes/20261231T003311Z-ca2a89ba37a9.json)

**设计**　按 T512/P128 原序核对 E07、M40、N40、P04 的图和批界。只用已封存的20批差值估标准差和改配率，留一敏感性；不取新图、不改阈值。需同尺度独立整头批。 train子集[0,640)，候选整头[160,512)，备选探针[384,512)，原探针[512,640)。无val。。

**判据**　目标0.05。另留128探针后56批的预期有效数能达到目标再考虑独立整头复核。若仅88批可达，仅容许固定旧探针的条件复核。旧20批合并仅列精度，不用于过门槛。上限不足或仅大效应可见即停止，不改变F37A判定。

**排除**　P34 非中心 t 尾概率在大非中心参数时出现 NaN，已有二分结果也违反效应越大所需样本越少的顺序，全部排除。原始输入无变化。P34R 用等价非中心 F 和独立数值积分核对边界，样本及关心差冻结。

### P34R　F37A

[20261231T003314Z-614f0e7ce6c1](../experiments/runs/20261231T003314Z-614f0e7ce6c1/) · [父记录 20261231T003238Z-c1d16bbec108](../experiments/runs/20261231T003238Z-c1d16bbec108/) · [冻结计划](../experiments/runs/20261231T003314Z-614f0e7ce6c1/plan.json) · [启动与环境](../experiments/runs/20261231T003314Z-614f0e7ce6c1/start.json) · [completed](../experiments/runs/20261231T003314Z-614f0e7ce6c1/end.json) · [inconclusive](../experiments/runs/20261231T003314Z-614f0e7ce6c1/notes/20261231T003418Z-519b2e276ae5.json)

**设计**　按 T512/P128 原序核对 E07、M40、N40、P04 的图和批界。只用已封存的20批差值估标准差和改配率，留一敏感性；不取新图、不改阈值。需同尺度独立整头批。 P34数值失败后用非中心t平方的非中心F等价计算，近端倍增括界，独立条件正态积分核实功效和MDE，差大于1e-6停。 train子集[0,640)，候选整头[160,512)，备选探针[384,512)，原探针[512,640)。无val。。

**判据**　目标0.05。另留128探针后56批的预期有效数能达到目标再考虑独立整头复核。若仅88批可达，仅容许固定旧探针的条件复核。旧20批合并仅列精度，不用于过门槛。上限不足或仅大效应可见即停止，不改变F37A判定。

**精度规划**　20/32 批改配，整头批差 SD 0.18583。固定探针、同方差独立批近似，关心差0.05需111有效批，留一估计25–117批。另留128探针预计35批，80%可辨差0.09058；复用旧探针预计55批，可辨差0.07148。全改配上限56或88批，均不足。M40已用过余352图的偏置，不能作新样本。停止本轮扩样，不能排除真实小效应。按当前率预计178个原始批，另需不重叠探针。

### P35　F25B

[20261231T003421Z-a9bc141b68bf](../experiments/runs/20261231T003421Z-a9bc141b68bf/) · [父记录 20261230T194101Z-99227e4a053f](../experiments/runs/20261230T194101Z-99227e4a053f/) · [冻结计划](../experiments/runs/20261231T003421Z-a9bc141b68bf/plan.json) · [启动与环境](../experiments/runs/20261231T003421Z-a9bc141b68bf/start.json) · [completed](../experiments/runs/20261231T003421Z-a9bc141b68bf/end.json) · [engineering](../experiments/runs/20261231T003421Z-a9bc141b68bf/notes/20261231T003628Z-cc19bc9f8c3a.json)

**设计**　固定 H[128,192)，核对 COCO 来源、许可编号、图片和权重哈希及历史干预重叠。沿用P09核心与格点到最近目标中心的网格距离。近组取前k，中组从20%分位取k，最远k配平核心。60–80%段按径向排序，相邻两两配对，≤0.10格者固定种子随机抽k对并随机翻转。只在门槛通过后提取缺失的FP32编码器输入和位置，保留原始张量。 H[128,192)，val开发序[640,704)，曾用于P18，未用于N38、P09或P31窗口。。

**判据**　至少40图可配且至少20图含小目标，全部非空核心图近中间隔≥1格、控制格成对差≤0.10格、无重复才进入固定时相全交叉。未过即停，不换图。仅材料核查。

**材料核验**　固定H[128,192)与先前N38、P09的96个图号及字节无重复，曾用于P18。64图均可配，40图含小目标，375对平衡格最大半径差0.09533格，近中最小间隔1.01193格。按许可仅恢复本地R50编码输入，未重复全模型预测。门槛通过，进入配对时相干预，本身不作方向证据。

### P36　F25B

[20261231T003633Z-302fbdca3b4d](../experiments/runs/20261231T003633Z-302fbdca3b4d/) · [父记录 20261231T003421Z-a9bc141b68bf](../experiments/runs/20261231T003421Z-a9bc141b68bf/) · [冻结计划](../experiments/runs/20261231T003633Z-302fbdca3b4d/plan.json) · [启动与环境](../experiments/runs/20261231T003633Z-302fbdca3b4d/start.json) · [completed](../experiments/runs/20261231T003633Z-302fbdca3b4d/end.json) · [inconclusive](../experiments/runs/20261231T003633Z-302fbdca3b4d/notes/20261231T004018Z-9e075fb50604.json)

**设计**　每图固定同一组格。核心和最远组反相。独立交叉核心时相c、近组同步n、中组同步m、成对远端身份s。近、中各用一组等数远端反相补位。16格中同表复用。主对照( c,1,0,s )减( c,0,1,1−s )只交换近中，逐层断言其余完全相同。各相位和身份另算近同步减反相，平均中组两态；中组同理。全组等权平均。距差必须复得近减中。 H[128,192)，val开发序[640,704)，曾用于P18，未用于N38、P09或P31窗口。。

**判据**　沿用方向门槛。近组同步四差均正、平均>1 AP且小目标净增；新增距离条件要求固定其他格的近减中四差均正、均值区间全正且小目标净增。全反向且近组低于−1削弱。两相位符号随早晚翻转且绝对晚早区间不含零才记时相线索。小目标直接交换命中变化不足20图不判群体方向。其余未决。仅限此稀疏协议，不由AP差或非加性断言内部因果、速度或跨模型收益。

**条件对照**　H64 每图16格、12套不同日程。近同步减反相四个 AP 差为−0.581、−0.766、+0.037、+0.456，平均−0.214 [−0.483,+0.196]。只换近中并固定其余格，平均−0.043 [−0.366,+0.336]，小目标净增1.5 [−0.75,+3.75]，仅9图变化。按绝对晚减早，近组 AP +0.460 [−0.257,+1.241]，总宽松和严格命中有增加，但含平衡格反向变化。未达同步、距离或时相AP判据，保留未决。停止同权重扩图。仅在独立稀疏模型有明确动机时复核。
