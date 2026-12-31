# DETR 现象与异常清单

截至 2026-12-29，依据 [研究快照 aa59121](https://github.com/victorzhong0110/DETR/tree/aa59121397f80905295971f3f03f79c1cdff8cc2) 的 [180 条登记](DETR-run-index.md)、[阶段一至二](DETR-phase-1-2.md)、[阶段三至五](DETR-phase-3-5.md) 和 [恢复与补充报告](DETR-recovery.md) 汇编。本文只整理已有证据，未新跑实验、重算指标或指定创新方向。

[逐层与标注](#layers) · [排序与校准](#scores) · [查询与注意力](#query) · [尺度与融合](#scale) · [匹配与训练](#train) · [教师与迁移](#teacher) · [记录异常](#audit) · [论文分歧 Q01–Q39](#papers)

## 先读这四组对照

|看起来矛盾的结果|应先核对什么|详见|
|---|---|---|
|末层平均更准，部分目标却从前 50 消失|框是否还在、类别是否正确、排名是否跌出限额|F01–F04|
|校准误差最低的一组，阈值召回为零|分数并列、阈值规则和实际接受的候选数|F10–F15|
|相同查询预算下，两种选槽方式都多命中，AP 一升一降|分别看覆盖、排名和近邻损伤。交互区间对应覆盖|F18–F21|
|过滤低质量匹配后总体 AP 上升，小目标 AP 下降|被过滤目标的尺度组成和拒绝后如何处理负项|F34–F36|

**读数约定**　AP、APₛ（小目标）、APₗ（大目标）和 AR 按点报告。覆盖率之差用百分点。ECE 为分箱校准误差，越低表示该分箱下预测置信度与命中频率越接近。独立命中按同类、IoU ≥ 0.50 的一对一匹配计数，特别注明的读数除外。重复候选含低分槽。AP 还受排序、多档 IoU 与评估器匹配规则影响。

**范围**　D256 是 COCO val2017 开发图，D64、D32 是其中的前缀。P128 来自 train2017，与 D256 后 128 图不同。P32 是 P128 前 32 图。公开权重可能见过这些数据。V4000 只对本轮筛选留出。各表以同一行内的同协议比较为准。末列数字按快照中完整索引的行序编号，点击直达原始运行目录，完整 ID 见链接。旧报告中的停止决定按当时范围阅读，后续补做项单列。

<a id="layers"></a>
## 1　从第 3 层到末层，目标去了哪里

|编号|已观察到的现象|解释边界|原件|
|---|---|---|---|
|F01|D256 全槽 AP 从第 1 层的 38.23 逐层升至 46.72。只看前 50，第 3→6 层追回 47 个，同时丢掉 28 个，净增 19 个。|平均改善和个体回退同时存在。|[13](../experiments/runs/20261228T194417Z-802e864d276b/) [14](../experiments/runs/20261228T194419Z-9d13bcd6c50f/) [32](../experiments/runs/20261228T194607Z-c8c7565bf025/) [33](../experiments/runs/20261228T194612Z-0ba7cbb9e1e0/) [34](../experiments/runs/20261228T194616Z-f2f6c5c463f8/) [35](../experiments/runs/20261228T194621Z-863d4001f078/) [36](../experiments/runs/20261228T194625Z-3e4431e6cbee/) [40](../experiments/runs/20261228T194639Z-e52d8fbb364a/)|
|F02|第 3 层已命中的小目标有 21/477 回退，比例 4.40%。中、大目标为 0.87%、0.49%。|按尺寸拆分是事后观察，分母仅含已命中目标。|[13](../experiments/runs/20261228T194417Z-802e864d276b/) [40](../experiments/runs/20261228T194639Z-e52d8fbb364a/) [44](../experiments/runs/20261228T194819Z-f2c6531421e3/)|
|F03|28 个回退中，15 个放宽到 100 槽即可恢复，1 个还要忽略类别，12 个没有合格几何框。|分别涉及 14、1、11 张图。三组都不足 20 张独立事件图，不能排因果强弱。|[13](../experiments/runs/20261228T194417Z-802e864d276b/) [40](../experiments/runs/20261228T194639Z-e52d8fbb364a/) [44](../experiments/runs/20261228T194819Z-f2c6531421e3/)|
|F04|前 50 中有 358 个目标两层都漏，其中 263 个为小目标，远多于 28 个回退。|“两端都漏”仍允许中间层或第 51–100 槽出现。|[13](../experiments/runs/20261228T194417Z-802e864d276b/) [40](../experiments/runs/20261228T194639Z-e52d8fbb364a/)|
|F05|末层全槽正确的 1,539 个配对中，569 个曾在早期同槽同时有更高真类分和 IoU，占 36.97%。|此处取严格 IoU > 0.50，分母是末层正确项，不可与 F02 相加。|[13](../experiments/runs/20261228T194417Z-802e864d276b/) [40](../experiments/runs/20261228T194639Z-e52d8fbb364a/) [44](../experiments/runs/20261228T194819Z-f2c6531421e3/)|
|F06|同一批预测只换类别判定，细类、上位类、忽略类别分别命中 1,539、1,558、1,595。D64 另见 361→366。|类别合并改变了判对条件和宏平均类别集合。|[23](../experiments/runs/20261228T194537Z-88c94a5444f6/) [92](../experiments/runs/20261229T030711Z-5e1760fcaa7a/) [154](../experiments/runs/20261229T032757Z-e72dd30f6a81/)|
|F07|标注框左移、右移 5% 框宽，AP50 仍为 65.85、65.99，AP75 却从 48.67 降到 47.16、44.99。|方向差异值得记录，单次标注扰动无法证明模型有固定偏向。|[14](../experiments/runs/20261228T194419Z-9d13bcd6c50f/) [28](../experiments/runs/20261228T194549Z-ccd7f5d7c527/) [29](../experiments/runs/20261228T194554Z-35f34092c86d/) [30](../experiments/runs/20261228T194559Z-480372456c5b/) [31](../experiments/runs/20261228T194603Z-6033e6aaead6/)|
|F08|中心不变，框放大、缩小 5% 后 AP 分别为 43.90、42.47，改配 58、62 个，原 AP 46.72。|面积字段同步调整，未重画轮廓。|[28](../experiments/runs/20261228T194549Z-ccd7f5d7c527/) [29](../experiments/runs/20261228T194554Z-35f34092c86d/) [30](../experiments/runs/20261228T194559Z-480372456c5b/) [31](../experiments/runs/20261228T194603Z-6033e6aaead6/)|
|F09|隐藏 186 个标注，三次随机删除使 178、179、179 个原正槽转负且真类梯度反向。优先删除小框为 180 个。|受交叉熵定义影响。模拟可观测即时监督变化，真实漏标率和训练损害未知。|[24](../experiments/runs/20261228T194540Z-052065de08a0/) [25](../experiments/runs/20261228T194542Z-0600a0e9d6d7/) [26](../experiments/runs/20261228T194545Z-7416233ac0fc/) [27](../experiments/runs/20261228T194547Z-cf3e44129d80/)|

<a id="scores"></a>
## 2　分数更可信，检测就更好用吗

|编号|已观察到的现象|解释边界|原件|
|---|---|---|---|
|F10|D256 后半，严格单调变换让 ECE 从 0.06696 恶化至 0.09399，AP 同为 50.175。|排序保持时，概率刻度仍可变坏。|[18](../experiments/runs/20261228T194520Z-e1915c8191c6/) [19](../experiments/runs/20261228T194523Z-f5c9418944d1/) [20](../experiments/runs/20261228T194527Z-23e31ab0889d/) [21](../experiments/runs/20261228T194531Z-68d5cf9e15bb/)|
|F11|全局分箱把 ECE 降到 0.00198，AP 却降到 45.620。按开发误报预算选阈值后，实际误报和召回均为零。|只剩 10 个分值，严格大于阈值的规则拒绝全部候选。|[18](../experiments/runs/20261228T194520Z-e1915c8191c6/) [19](../experiments/runs/20261228T194523Z-f5c9418944d1/) [20](../experiments/runs/20261228T194527Z-23e31ab0889d/) [21](../experiments/runs/20261228T194531Z-68d5cf9e15bb/)|
|F12|只恢复箱内原排序，全局分箱 AP 回到 50.171。尺寸分箱从 46.439 只回到 47.832。|全局损失多与并列有关。尺寸分箱还有跨箱换序。不能把原 ECE 赋给重排后的序位分数。|[18](../experiments/runs/20261228T194520Z-e1915c8191c6/) [19](../experiments/runs/20261228T194523Z-f5c9418944d1/) [20](../experiments/runs/20261228T194527Z-23e31ab0889d/) [21](../experiments/runs/20261228T194531Z-68d5cf9e15bb/) [42](../experiments/runs/20261228T194753Z-637263b62c5c/) [43](../experiments/runs/20261228T194757Z-a79c95cd1396/)|
|F13|P128 原 ECE 0.059572，只学正斜率为 0.057965，加偏置后种子 42 为 0.006243。三次偏置都约 −2.08。|在这组评分头中，额外偏置很重要。P128 用于选型。|[69](../experiments/runs/20261228T205035Z-74ff372f55c4/) [70](../experiments/runs/20261228T205039Z-c37076e003a7/) [71](../experiments/runs/20261228T205044Z-463a2ef55e62/) [72](../experiments/runs/20261228T205050Z-b6d1268dc4d2/) [73](../experiments/runs/20261228T205055Z-8b805de82a47/) [74](../experiments/runs/20261228T205100Z-69621c29bb16/) [75](../experiments/runs/20261228T205106Z-b3a06c78bafc/) [76](../experiments/runs/20261228T205111Z-f6f6ac5248ec/) [77](../experiments/runs/20261228T205115Z-7c3773a660dc/) [78](../experiments/runs/20261228T205121Z-01bcded694ff/)|
|F14|V4000 原 ECE 0.066266，三种子降至 0.007533、0.008582、0.011083。AP 均为 42.4294，AR100 均为 57.6036。|按图重抽区间均通过原判据。三组共用 388,973 个有效槽，不能算三份独立测试集。|[87](../experiments/runs/20261229T002147Z-4b6952a51f43/) [88](../experiments/runs/20261229T002223Z-fdba8d9e3c81/) [89](../experiments/runs/20261229T002254Z-adb660d663e6/) [90](../experiments/runs/20261229T002325Z-4ca4a7ad0ce7/)|
|F15|原阈值 0.937511 映射为 0.620094、0.636478、0.677052，逐槽决策变化均为 0。V4000 均有 2,962 次误报，即 0.7405 次/图，高于开发目标 0.5。|保序并同步映射阈值保留了决策，未修复跨划分的误报漂移。|[76](../experiments/runs/20261228T205111Z-f6f6ac5248ec/) [87](../experiments/runs/20261229T002147Z-4b6952a51f43/) [88](../experiments/runs/20261229T002223Z-fdba8d9e3c81/) [89](../experiments/runs/20261229T002254Z-adb660d663e6/) [90](../experiments/runs/20261229T002325Z-4ca4a7ad0ce7/)|
|F16|末层 NMS 0.7 将重复候选从 5,842 减至 1,319，AP 仅增 0.09，AR100 下降 1.81，损伤 5/575 对近邻。0.8 时仍有 2,227 个重复，近邻损伤为零。|两个阈值都没达到 +0.5 AP 门槛。|[14](../experiments/runs/20261228T194419Z-9d13bcd6c50f/) [16](../experiments/runs/20261228T194510Z-7b3ad6cac7f3/) [17](../experiments/runs/20261228T194515Z-74b24cc41c2c/)|
|F17|只保留前 10、30、50 项，分别损伤 281、84、37 对近邻。前 50 的 AP 为 46.42，离全槽 46.72 很近。|输出截断可以掩盖局部损失，解码器已经完成计算。|[14](../experiments/runs/20261228T194419Z-9d13bcd6c50f/) [37](../experiments/runs/20261228T194629Z-e2b6b75f1a5e/) [38](../experiments/runs/20261228T194632Z-81571d6e640b/) [39](../experiments/runs/20261228T194635Z-7f788f544bcf/)|

<a id="query"></a>
## 3　同样数量的查询，哪些目标被保住

D64 共 417 个有效目标、127 对原先双命中的近邻。固定 50 或按密度给一半图 25、另一半 75，两者共用 3,200 个尾段查询。这里按整批密度排名，尚未验证单图在线分配或相同延迟。

|编号|已观察到的现象|解释边界|原件|
|---|---|---|---|
|F18|固定 K=50，去重再补足让重复从 819 降到 525，命中却从 342 降到 341，APₛ 从 29.59 升至 30.97。按分数十分位随机抽取命中 340。|重复、覆盖与小目标 AP 的方向不同。|[47](../experiments/runs/20261228T201806Z-93b9474fb853/) [53](../experiments/runs/20261228T201954Z-fe45fc6fe10c/) [125](../experiments/runs/20261229T031354Z-1b95e0b2267f/) [172](../experiments/runs/20261229T052052Z-4b73b6d76818/)|
|F19|单独换去重规则，K=25、50、75 的命中差为 +5、−1、+1。三个覆盖差区间都跨零。|不能拿 K=25 的点估计代表全部预算。|[47](../experiments/runs/20261228T201806Z-93b9474fb853/) [53](../experiments/runs/20261228T201954Z-fe45fc6fe10c/) [115](../experiments/runs/20261229T031258Z-b649a58d35d4/) [118](../experiments/runs/20261229T031313Z-646da9ec321f/) [122](../experiments/runs/20261229T031329Z-2908b45cb8e3/) [124](../experiments/runs/20261229T031339Z-581f885e6a8a/) [174](../experiments/runs/20261229T052236Z-71839a1dc7f0/)|
|F20|按分数选槽，固定→按图分配，命中 342→350，受损近邻 16→6，AP 51.1463→50.3509。|覆盖改善，但 AP 损失超过原门槛。|[47](../experiments/runs/20261228T201806Z-93b9474fb853/) [126](../experiments/runs/20261229T031408Z-cf7b1e8d5d33/) [127](../experiments/runs/20261229T031415Z-4f080596c5c3/) [172](../experiments/runs/20261229T052052Z-4b73b6d76818/) [174](../experiments/runs/20261229T052236Z-71839a1dc7f0/)|
|F21|去重再补足时，同样改配额，命中 341→352，受损近邻 14→6，AP 51.2271→52.2618。|后补的探索格。两种规则的覆盖效应之差区间为 [−0.71, 2.10] 个百分点，不能直接用于 AP。|[53](../experiments/runs/20261228T201954Z-fe45fc6fe10c/) [172](../experiments/runs/20261229T052052Z-4b73b6d76818/) [175](../experiments/runs/20261229T052440Z-a3e87bfe3871/) [178](../experiments/runs/20261229T052518Z-41486a6816d7/)|
|F22|10,000 次平衡随机配额中，达到对应密度分配命中数的次数分别为 2 和 1。全 100 槽仍命中 361。|重采样固定原分配，未重选密度分界。随机计数不能充当部署收益或独立确认。|[92](../experiments/runs/20261229T030711Z-5e1760fcaa7a/) [174](../experiments/runs/20261229T052236Z-71839a1dc7f0/) [175](../experiments/runs/20261229T052440Z-a3e87bfe3871/) [178](../experiments/runs/20261229T052518Z-41486a6816d7/)|
|F23|D32 末三层自注意力只看同槽时 AP 50.40，比整条输出置零的 56.05 更低。两者都伤及 9 对近邻，重复却为 1,346 和 959。|同槽仍经过值与输出投影。两种操作无法等同。|[54](../experiments/runs/20261228T202156Z-ee754473ebe6/) [56](../experiments/runs/20261228T202239Z-c7883d0185a5/) [62](../experiments/runs/20261228T202744Z-054c42ab6dab/) [64](../experiments/runs/20261228T202850Z-b937ce0a7a06/)|
|F24|随机置零约 30% 的 QKV 投影权重后，AP 57.31→57.21，重复 889→1,103，命中 190→186。|只做了一种损伤配置。平均 AP 接近不能证明可删层。|[56](../experiments/runs/20261228T202239Z-c7883d0185a5/) [62](../experiments/runs/20261228T202744Z-054c42ab6dab/) [64](../experiments/runs/20261228T202850Z-b937ce0a7a06/)|
|F25|编码器后五层仅更新 30% 位置，响应排序、随机、真值区域优先命中 97、69、84 / 221，AP 分别 16.45、14.79、16.59。|真值区域优先未在命中数上领先。中心是否落框不保证每个目标获得有效位置，掩码也不证明真实加速。|[56](../experiments/runs/20261228T202239Z-c7883d0185a5/) [98](../experiments/runs/20261229T031111Z-c521db2454e4/) [103](../experiments/runs/20261229T031147Z-0f25d554570b/) [108](../experiments/runs/20261229T031221Z-3612871cfab2/) [172](../experiments/runs/20261229T052052Z-4b73b6d76818/)|

<a id="scale"></a>
## 4　多看一块图和增加一层特征

|编号|已观察到的现象|解释边界|原件|
|---|---|---|---|
|F26|D64 低分整图加密度窗，多命中 18 个，APₛ 增 4.76，APₗ 降 6.43。换成高分辨率整图作基线，局部重看的 APₛ 低 12.07。|同一结果换参照后结论改变。|[58](../experiments/runs/20261228T202257Z-4cd55864851f/) [59](../experiments/runs/20261228T202303Z-c2462b650db8/) [61](../experiments/runs/20261228T202406Z-2ded6c9616aa/) [129](../experiments/runs/20261229T031541Z-b38961913806/) [132](../experiments/runs/20261229T031602Z-ea37f48bdfcc/) [173](../experiments/runs/20261229T052143Z-01fcf55ca908/)|
|F27|轮换、最高分、密度选窗各命中 335、344、345 个，AP 44.28、43.33、44.03。|命中最多和 AP 最高的规则不同。|[93](../experiments/runs/20261229T030734Z-5f2aca95a3ba/) [130](../experiments/runs/20261229T031548Z-8f4bc52caa33/) [131](../experiments/runs/20261229T031555Z-ed6e305f1b9a/) [132](../experiments/runs/20261229T031602Z-ea37f48bdfcc/)|
|F28|真值事后选单窗能命中 365 个，45/64 张相对低分整图净增为零。|净增为零允许得失抵消。事后选择用到了真值，不能部署，也不是 AP 上界。|[129](../experiments/runs/20261229T031541Z-b38961913806/) [132](../experiments/runs/20261229T031602Z-ea37f48bdfcc/) [155](../experiments/runs/20261229T032803Z-39e6899e7d53/)|
|F29|四窗全用命中 373 个，超过强整图的 361 个，APₛ 33.00 对 31.00，总 AP 却只有 45.25 对 52.95。|四窗需要额外调用，不能写成同成本优势。|[58](../experiments/runs/20261228T202257Z-4cd55864851f/) [93](../experiments/runs/20261229T030734Z-5f2aca95a3ba/) [133](../experiments/runs/20261229T031609Z-57ff57d1a30c/) [173](../experiments/runs/20261229T052143Z-01fcf55ca908/)|
|F30|整图和密度单窗路线平均输入约 90.01 万、90.06 万像素。CPU 耗时中位 2,721、2,464 ms，逐图比值中位 0.911。|64 对随机顺序，四分位 0.793–1.006。未满足预设 ±5% 等时范围，宿主有其他任务。|[173](../experiments/runs/20261229T052143Z-01fcf55ca908/)|
|F31|P128 固定网格加 C4，APₛ 9.7520→9.8486，AP50 64.7303→64.7257，AP75 45.5109→45.5093。|只测池化、通道分组均值和局部可学增量，未过 +1 APₛ 门槛。|[96](../experiments/runs/20261229T031101Z-727fb51e6ac1/) [102](../experiments/runs/20261229T031145Z-96396d8e24f4/) [166](../experiments/runs/20261229T051827Z-1887c23ac216/)|
|F32|动态门控在小中大目标中心均值为 0.50417、0.50415、0.50372，空间读数标准差约 0.00036，增量相对范数均值仅 0.000292。|门控接近常数，增量也很小。均值化、空间打乱或共享标量几乎不改变结果，无法据此否定充分训练的空间融合。|[102](../experiments/runs/20261229T031145Z-96396d8e24f4/) [121](../experiments/runs/20261229T031321Z-d985b3e80103/) [128](../experiments/runs/20261229T031458Z-01e593c48d54/) [137](../experiments/runs/20261229T031816Z-ddec9164ded9/) [148](../experiments/runs/20261229T032403Z-91b96c1d7c27/) [166](../experiments/runs/20261229T051827Z-1887c23ac216/)|

<a id="train"></a>
## 5　匹配、标签和优化

以下涉及训练的读数按原任务分开看。单步分类器、32 步偏置、冻结 RT-DETR 的分类增益与偏置，更新的参数不同。320/533 的 DETR 探针基线不能替代 800/1333 的整图基线。

|编号|已观察到的现象|解释边界|原件|
|---|---|---|---|
|F33|D256 中 253 张有有效目标的图未见总代价差低于 10⁻¹⁰ 的并列，每个改配目标的差值下四分位却只有 0.03937。|最优解唯一与次优解很接近可以同时成立。单步训练的近似阈值另取 0.13517。|[22](../experiments/runs/20261228T194535Z-9626cf03d142/) [79](../experiments/runs/20261228T205126Z-c00fdf74cd62/) [80](../experiments/runs/20261228T205133Z-be63bf8718cf/) [81](../experiments/runs/20261228T205139Z-3e80311c3475/)|
|F34|同状态分类代价从 −p 换为 −log p，改配 95/884，其中小目标 52/303。AP 42.2547→42.3758，APₛ 9.7957→9.7091。|改变类别代价幅度会改变它与几何项的相对影响。|[162](../experiments/runs/20261229T051710Z-b76181e3d13e/) [163](../experiments/runs/20261229T051719Z-aa831442457b/) [179](../experiments/runs/20261229T052618Z-b201f5556765/)|
|F35|IoU < 0.3 的匹配改背景且不重配，拒绝的 131 个里有 111 个小目标。AP 升到 42.4833，APₛ 降到 9.7328。|小目标分母为 303，全部目标 884。这里同时失去正项并引入背景监督。|[162](../experiments/runs/20261229T051710Z-b76181e3d13e/) [165](../experiments/runs/20261229T051738Z-59934005d6cb/) [179](../experiments/runs/20261229T052618Z-b201f5556765/)|
|F36|只把回归项改为全批归一化，AP 42.2965，APₛ 9.5121。71 张含小目标图的局部正项梯度范数均值由 2.988 变为 2.959。|范数在批归一化前记录，不能用来代表最终更新大小。|[162](../experiments/runs/20261229T051710Z-b76181e3d13e/) [164](../experiments/runs/20261229T051727Z-4ccff79e71ab/) [179](../experiments/runs/20261229T052618Z-b201f5556765/)|
|F37|8 批单步分类实验中，最优、近似平局换次优、各半的平均探针损失变化分别为 −0.00006563、−0.00007591、−0.00007119。|次优读数略好，但只有 5 批发生干预。未更新框与解码器。|[79](../experiments/runs/20261228T205126Z-c00fdf74cd62/) [80](../experiments/runs/20261228T205133Z-be63bf8718cf/) [81](../experiments/runs/20261228T205139Z-3e80311c3475/)|
|F38|自由轨迹仅 7 张图发生 21 次改配图事件，20 次符合保留条件。32 个检查点里只有 1 步存在同额选择空间。|几乎没有机会区分策略。固定轨迹下的 1,000 次随机抽取不能替代闭环训练。|[117](../experiments/runs/20261229T031306Z-88f28e216ae9/) [120](../experiments/runs/20261229T031318Z-2fb44ce7f559/) [123](../experiments/runs/20261229T031329Z-8053eb39fa4d/) [161](../experiments/runs/20261229T051703Z-da3d63a8ab31/)|
|F39|RT-DETR 冻结探针中，置信指数从 0 变到 0.25，在两种 IoU 指数下 AP 差约 −0.000017 和 −0.000169。|固定框与指派，仅改评分头，无法复现完整训练反馈。|[138](../experiments/runs/20261229T031929Z-71f05b036c2b/) [139](../experiments/runs/20261229T031937Z-4a0a7eb12ac6/) [141](../experiments/runs/20261229T031946Z-68ff19e9b3a3/) [142](../experiments/runs/20261229T031954Z-701c1fec8603/) [143](../experiments/runs/20261229T032002Z-6d9d85e215bf/) [157](../experiments/runs/20261229T051416Z-195314aed657/)|
|F40|Focal、QFL、VFL 和分类损失加倍的 AP 都在约 70.17 附近，未达 0.5 点差。|只更新类别增益和偏置，不能据此宣称损失函数等价。|[138](../experiments/runs/20261229T031929Z-71f05b036c2b/) [144](../experiments/runs/20261229T032010Z-7176d59289cc/) [145](../experiments/runs/20261229T032017Z-f06677ec0306/) [146](../experiments/runs/20261229T032025Z-5de0fb1abbe3/) [147](../experiments/runs/20261229T032032Z-4695b0fe02bc/)|
|F41|原 k5 有 3,416/4,300 个辅助正槽在主路为负，共享梯度余弦均值仍约 +0.518。|槽标签冲突与整个参数向量的梯度方向是不同统计量。|[97](../experiments/runs/20261229T031111Z-8a1033d8a3f6/) [101](../experiments/runs/20261229T031142Z-c7c2e5da752a/) [104](../experiments/runs/20261229T031152Z-b908af59211a/) [105](../experiments/runs/20261229T031202Z-08f85743bf1a/) [106](../experiments/runs/20261229T031211Z-d190d2dd7d81/) [157](../experiments/runs/20261229T051416Z-195314aed657/)|
|F42|固定背景总权重并按可用槽封顶，k1→k5 命中同为 613，重复 1,952→1,960，AP 42.2547→42.1662。|原始 k5 与守恒版本分开看。多个正例未带来相应的独立覆盖。|[97](../experiments/runs/20261229T031111Z-8a1033d8a3f6/) [101](../experiments/runs/20261229T031142Z-c7c2e5da752a/) [176](../experiments/runs/20261229T052448Z-cac3c7406742/) [177](../experiments/runs/20261229T052459Z-e153794f2c9c/)|
|F43|隐藏 88/884 个标签后 AP 从 42.2547 变为 42.4243，忽略相应负项为 42.4083。|与 F09 的即时梯度反向不矛盾。点差未过 0.5，忽略策略借用了隐藏真值。|[97](../experiments/runs/20261229T031111Z-8a1033d8a3f6/) [99](../experiments/runs/20261229T031121Z-5b8a046bb949/) [100](../experiments/runs/20261229T031131Z-bee3175d0517/)|
|F44|固定 P32，训练期开 Dropout 第 5 步为 38.1012，低于对照 38.8521，终点却是 38.4381 对 38.3405。|归一曲线面积 38.0097 对 38.0649。早期、终点和全程给出不同排序。|[96](../experiments/runs/20261229T031101Z-727fb51e6ac1/) [136](../experiments/runs/20261229T031733Z-cb270389b68c/) [180](../experiments/runs/20261229T052624Z-e4ee5a99a420/)|
|F45|同一 P32 终点，6 层对照 38.3405，截至 2 层为 35.7906，去掉编码器仅 0.0036。|冻结结构被直接改变后只有局部适应，不可推断原生浅层模型从头训练的上限。|[96](../experiments/runs/20261229T031101Z-727fb51e6ac1/) [134](../experiments/runs/20261229T031621Z-d2621857790a/) [135](../experiments/runs/20261229T031641Z-b182bf2d6fd8/) [180](../experiments/runs/20261229T052624Z-e4ee5a99a420/)|

<a id="teacher"></a>
## 6　教师、伪标签与模型迁移

|编号|已观察到的现象|解释边界|原件|
|---|---|---|---|
|F46|末层全教、只教 IoU 更好的实例、不教分别为 42.2385、42.2323、42.2504。逐批逐尺度固定 478 项后，三次随机为 42.1820、42.2632、42.2954。|优选未稳定超过等量随机。优化的是共享偏置，不能据此判断完整蒸馏。|[107](../experiments/runs/20261229T031220Z-6a037a600e17/) [109](../experiments/runs/20261229T031231Z-5fc7c2a2c2fa/) [111](../experiments/runs/20261229T031241Z-b6a0330d4bc9/) [113](../experiments/runs/20261229T031253Z-1988510796e5/) [158](../experiments/runs/20261229T051503Z-1a572f7a7989/) [159](../experiments/runs/20261229T051513Z-b24ad94301cc/) [160](../experiments/runs/20261229T051521Z-00f362ed52eb/)|
|F47|DC5 教师的无蒸馏、只教颈部、只教编码器、两处都教分别为 42.2925、42.3380、42.2224、42.3831。|编码器单加略降，配合颈部略升。交互 +0.1152 AP，单种子。|[149](../experiments/runs/20261229T032524Z-445091bfe815/) [150](../experiments/runs/20261229T032650Z-8954f76b3954/) [151](../experiments/runs/20261229T032650Z-c5a4e4de9f48/) [152](../experiments/runs/20261229T032651Z-06d90532aaf1/) [153](../experiments/runs/20261229T032651Z-3763a3e7c4e0/) [157](../experiments/runs/20261229T051416Z-195314aed657/)|
|F48|D64 伪标签按图和类别配平后，混合代价与阈值 0.2、0.4、0.6 的命中对比分别为 275 对 358、158 对 316、123 对 247，每对共同分母为 1,094、440、278。|混合代价没有纯度优势，未测学生最终效果。|[112](../experiments/runs/20261229T031248Z-870c925b0d3d/) [114](../experiments/runs/20261229T031257Z-b21d757d180a/) [116](../experiments/runs/20261229T031305Z-ae5a58105ca1/) [119](../experiments/runs/20261229T031315Z-4d4bccbe6a69/)|
|F49|同一 RT-DETR 输出从 300 项限制为 100 项，D64 AP 60.8625→60.1886，命中 397→389。|跨架构比较须先统一输出限额，同时仍有训练和输入尺寸差异。|[95](../experiments/runs/20261229T030823Z-bb67f9946766/) [110](../experiments/runs/20261229T031239Z-0dc5255b1ecf/)|
|F50|P128 干净 AP 41.0189。仅对编码器、解码器矩阵权重作 8 位舍入分别为 40.6182、41.2095，4 位分别为 37.6132、39.5666。|解码器 8 位读数略高，不能解释为稳定提升。浮点执行，未验证整数算子或硬件加速。|[94](../experiments/runs/20261229T030820Z-886c86a6ac33/) [167](../experiments/runs/20261229T051854Z-8ca71b7d82dc/) [168](../experiments/runs/20261229T051915Z-2693c0569959/) [169](../experiments/runs/20261229T051935Z-d0fa5dd72443/) [170](../experiments/runs/20261229T051956Z-08a480f10a21/) [171](../experiments/runs/20261229T052019Z-f359a63e8666/)|

<a id="audit"></a>
## 7　容易误判的实验异常和真实故障

180 条登记中 175 条正常退出，4 条失败，1 条不完整。正常退出只表示程序完成。下列失败、缺失和登记前异常不参与性能比较。已纠正的结果与原始结果分别保留。

|编号|发生了什么|清单采用的处理|证据|
|---|---|---|---|
|X01|首次环境检查缺 torch，导入即退出。|未加载数据，不作为模型失败。|[1](../experiments/runs/20261228T021643Z-7ccf07eba60e/) [2](../experiments/runs/20261228T021832Z-9939a9ad4811/) [3](../experiments/runs/20261228T021852Z-8b7530e003da/)|
|X02|官方整包及部分逐图请求返回 503，改用镜像。|核过尺寸与当次文件指纹，未与另一份官方副本交叉校验。|[4](../experiments/runs/20261228T193550Z-e19f136dcbcf/) [5](../experiments/runs/20261228T193551Z-f5fd3daf8631/) [44](../experiments/runs/20261228T194819Z-f2c6531421e3/)|
|X03|NMS 首次运行以数组索引列表，首图失败。|只用修正后同逻辑重试及另一阈值。|[15](../experiments/runs/20261228T194423Z-167ed3ed9b48/) [16](../experiments/runs/20261228T194510Z-7b3ad6cac7f3/) [17](../experiments/runs/20261228T194515Z-74b24cc41c2c/)|
|X04|箱内排序第一次越过 D256 尝试读取第 257 张缓存。另有一次重试计划文件名错误，登记前停止。|缺缓存即退出，没有读取留出预测。采用下标 128–255 的修正版本。|[41](../experiments/runs/20261228T194730Z-aae40dd0b393/) [42](../experiments/runs/20261228T194753Z-637263b62c5c/) [43](../experiments/runs/20261228T194757Z-a79c95cd1396/)|
|X05|旧排名数组与进程 rank 重名，首次重建 SQLite 索引失败。|384 条事件的进程号记 NULL，后续排名改用 rank_scores。原 JSON 保留。|[42](../experiments/runs/20261228T194753Z-637263b62c5c/) [43](../experiments/runs/20261228T194757Z-a79c95cd1396/) [45](../experiments/runs/20261228T194954Z-896cc3cf7009/)|
|X06|V4000 的 [2200,2800) 分片中断，只保留 410 条进度事件。|整段排除，完整重跑取代其评分资格。保留原 incomplete。|[83](../experiments/runs/20261228T210313Z-72e126c27610/) [84](../experiments/runs/20261229T000423Z-f62f7c801576/)|
|X07|远端 k1 曾只有登记。旧工作树含真实封存，另一个工作树有 fetch 登记时的早期副本。|同 ID 不重复计数。恢复 65 条中有 3 条与远端重叠。两模型各 256 图的顺序、特征指纹、解码及 P128 指标复核一致。|[91](../experiments/runs/20261229T030612Z-f8ded37c4cec/) [94](../experiments/runs/20261229T030820Z-886c86a6ac33/) [95](../experiments/runs/20261229T030823Z-bb67f9946766/) [97](../experiments/runs/20261229T031111Z-8a1033d8a3f6/) [156](../experiments/runs/20261229T051331Z-67efd1315968/) [157](../experiments/runs/20261229T051416Z-195314aed657/)|
|X08|shuffle 在首个训练批次因 NumPy 整数种子类型失败。|失败没有端点。只用显式转换类型后的子运行。|[140](../experiments/runs/20261229T031937Z-99c1543537e0/) [148](../experiments/runs/20261229T032403Z-91b96c1d7c27/)|
|X09|教师优选 478 项，原随机 479 项。|原随机保留作历史记录，严格等量比较采用三次重新抽样。|[111](../experiments/runs/20261229T031241Z-b6a0330d4bc9/) [113](../experiments/runs/20261229T031253Z-1988510796e5/) [158](../experiments/runs/20261229T051503Z-1a572f7a7989/) [159](../experiments/runs/20261229T051513Z-b24ad94301cc/) [160](../experiments/runs/20261229T051521Z-00f362ed52eb/)|
|X10|保留指派 104 图次，随机保留 92 图次。|两条轨迹改变后可选池不同，不能宣称等量。见 F38。|[117](../experiments/runs/20261229T031306Z-88f28e216ae9/) [120](../experiments/runs/20261229T031318Z-2fb44ce7f559/) [123](../experiments/runs/20261229T031329Z-8053eb39fa4d/) [161](../experiments/runs/20261229T051703Z-da3d63a8ab31/)|
|X11|dual 与 isolated 的冻结查询副本计算等价，读数一致。|这两臂没有识别原生隔离机制，不能当成两次独立支持。|[104](../experiments/runs/20261229T031152Z-b908af59211a/) [105](../experiments/runs/20261229T031202Z-08f85743bf1a/) [106](../experiments/runs/20261229T031211Z-d190d2dd7d81/)|
|X12|早期曲线使用 P32，原终点使用 P128。|采用 commonCurve 的 P32 终点做纵向比较。原 P128 仅作同划分横比。|[96](../experiments/runs/20261229T031101Z-727fb51e6ac1/) [134](../experiments/runs/20261229T031621Z-d2621857790a/) [135](../experiments/runs/20261229T031641Z-b182bf2d6fd8/) [136](../experiments/runs/20261229T031733Z-cb270389b68c/) [180](../experiments/runs/20261229T052624Z-e4ee5a99a420/)|
|X13|首版历史包缺报告的一个中间版本，裸库恢复报缺失 blob。|保留两版与日志，使用 v2。重验覆盖 180 条源码树。|[初验](recovery-history/first-fsck.log) · [复验](recovery-history/retry-fsck.log)|
|X14|阶段报告曾写“停止扫 K”“未同机计时”，后续另有补做。|按运行先后阅读。补做不能改写为原先已通过的预设检验。|[阶段记录](DETR-phase-3-5.md) · [后续记录](DETR-recovery.md)|

<a id="papers"></a>
## 8　论文里的反转、参照差异和待核问题

下表转述仓库已有文献审查，点击 Q 编号回到来源。Q01–Q35 对应原对照稿，Q36–Q39 对应 [补充审查](https://github.com/victorzhong0110/DETR/blob/c08ce64a6bed2f0b341bb571b34823f8cc9a6564/docs/DETR-supplement-chatgpt-deepseek-2026-12-29.md)。最右列仅列相近实验，不能据此认定跨论文复现成功。E00、E15 行引用的是原表数字复核。

|问题|文献现象|仓库对应或缺口|
|---|---|---|
|[Q01](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q01)|混合查询选择在 DINO 增 0.5 AP，在 MDS-DETR 降 0.5。初始化之前的配置不同。|F18–F22 只改尾段|
|[Q02](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q02)|引入置信度项出现 −0.8 与 +0.5。后一项同时减小了 IoU 指数。|F39|
|[Q03](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q03)|解码器 2→6 层，Efficient DETR −0.8，DINO +3.0。|F45 仅截断适应|
|[Q04](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q04)|末层 NMS 的方向随模型和候选分配改变。|F16|
|[Q05](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q05)|N84 增加编码器在 50 轮下降，300 轮上升。|F45 只测冻结损伤|
|[Q06](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q06)|关闭解码器 Dropout 在 50 轮增益，300 轮转负。|F44|
|[Q07](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q07)|QFL 在 ATSS +0.7，在 DINO −1.4。|F40|
|[Q08](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q08)|DINO 相对 H-DETR 的小目标差从原论文 +0.8 变为 detrex −0.8。|缺同实现对照|
|[Q09](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q09)|H-DETR 全共享表现较好，Mr. DETR 完全共享同一路线时主路 47.6→41.6。|F41–F42、X11|
|[Q10](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q10)|蒸馏收益随注入位置及另一处是否开启而变号。|F47|
|[Q11](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q11)|同一 P4 解码入口，增加骨干特征层在监督预训练下 +1.6，掩码预训练下 +0.1。|F31–F32|
|[Q12](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q12)|总体精度随层数改善，逐例最优层不一定是末层。|F01–F05|
|[Q13](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q13)|同一分层监督对 1,800 查询基线三档均正，对分支方案是 −0.3、+0.3、0。|E00 [6](../experiments/runs/20261228T193653Z-84b59fce3dd0/)|
|[Q14](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q14)|切片相比弱整图获益，在强整图前可能落后。R32 报告的是 AP50。|F26–F30|
|[Q15](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q15)|数量、位置、排序分别改变结果。N18 两档换排序均 +0.4，R53 同 K 空间去重为 0。|F18–F22|
|[Q16](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q16)|小目标瓶颈随浅层接入、损失平衡、类别粒度与 IoU 阈值改变。|F06–F08、F31|
|[Q17](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q17)|移除自注意力后 AP 和 AR 下降幅度不同，局部权重损伤也不同于删层。|F23–F24|
|[Q18](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q18)|Sparse DETR 的 10% 更新相对两种参考分别 +1.4 和 −0.7。|F25|
|[Q19](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q19)|跨步匹配、正例数量和注意力定位均被用来解释慢收敛，单因素证据不足。|F37–F45|
|[Q20](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q20)|部分视频帧下采样更准，不能把训练分辨率与测试分辨率合为一项。|F26–F30|
|[Q21](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q21)|额外预训练可使小目标 AP 增、大目标 AP 微降。节省开销不等于无需预训练。|缺同起点训练|
|[Q22](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q22)|Semi-DETR 相对 MixPL 在 50、100、150-shot 分别 +1.3、−4.6、+0.6。|缺同协议复评|
|[Q23](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q23)|校准可保持类别却改变跨样本排序，严格单调的标量变换另看。|F10–F15|
|[Q24](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q24)|一对多放在主路、重复标签或辅助查询组，效果不一致，正例更多也可能更差。|F41–F42|
|[Q25](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q25)|一对多加 NMS 对混合训练一对一分支，12、24、36 轮差为 +0.7、+0.3、−1.2。|F16 未改变训练|
|[Q26](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q26)|可学习稀疏对应在 N07 中总体 +0.7，小目标 −0.5。|F33–F38|
|[Q27](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q27)|普通定位蒸馏在 S09 表中 53.8→53.7，不能用正文概述替代原表。|F05、F46|
|[Q28](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q28)|OCL 使白天雾景 AP50 降 0.4，夜雨升 1.6。整套方案与单模块的参照不同。|缺天气分组|
|[Q29](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q29)|旋转检测加入宽高有益，再加入角度反降 0.24 AP50。|F07–F08 仅水平框|
|[Q30](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q30)|H-DETR 分类权重加倍，两套学习率下分别 +0.2、−0.1。|F40|
|[Q31](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q31)|N73 的代价筛选精度下降、召回上升，学生 mAP 42.8→43.5。最高召回方案也未夺冠。|F48 仅审计纯度|
|[Q32](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q32)|学习选窗相对全图约 +3.28，相对密度规则仅 +0.035。|F27–F28|
|[Q33](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q33)|AI-TOD 固定 300、500、900 个查询时 AP 为 25.3、27.1、25.9。|F17–F22|
|[Q34](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q34)|N19、R31、N32 各自的四格交互为 +2.58、+1.81、−3.10，不能跨论文相加。|E15 [7](../experiments/runs/20261228T193653Z-ca5d22fb78a8/)、F21、F47|
|[Q35](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md#q35)|DINO 换 VFL，AP50 上升而 AP75 下降。N53 开关关系模块时 VFL 增益都为正。|F40|
|[Q36](https://github.com/victorzhong0110/DETR/blob/c08ce64a6bed2f0b341bb571b34823f8cc9a6564/docs/DETR-supplement-chatgpt-deepseek-2026-12-29.md)|N62 的干净集首尾模型在作者指定扰动下互换，其他扰动的排名不同。|缺同协议鲁棒性复评|
|[Q37](https://github.com/victorzhong0110/DETR/blob/c08ce64a6bed2f0b341bb571b34823f8cc9a6564/docs/DETR-supplement-chatgpt-deepseek-2026-12-29.md)|Shiftmax 对 Tiny 的损失最大，投影量化损失却随规模增大。|F50 仅权重舍入|
|[Q38](https://github.com/victorzhong0110/DETR/blob/c08ce64a6bed2f0b341bb571b34823f8cc9a6564/docs/DETR-supplement-chatgpt-deepseek-2026-12-29.md)|Pix2seq 相对同骨干 DETR 出现 AP50 降、AP75 升、小目标升、大目标降。|F31 仅指标分解|
|[Q39](https://github.com/victorzhong0110/DETR/blob/c08ce64a6bed2f0b341bb571b34823f8cc9a6564/docs/DETR-supplement-chatgpt-deepseek-2026-12-29.md)|类别间自注意力使 COCO 类别召回升 0.9，V3Det 降 5.4，后者 AP 仍升 0.2。|缺大词表原生模型|

另有两项全文核读修正，均见 [补充审查第二节](https://github.com/victorzhong0110/DETR/blob/c08ce64a6bed2f0b341bb571b34823f8cc9a6564/docs/DETR-supplement-chatgpt-deepseek-2026-12-29.md)。N08 的反向共享梯度单开时有负效应，不能把组合收益全部归给它。N22 在 TT100K 上的几张定量表都支持 EMM 领先 GRACE，附录 D 只有讨论，原先怀疑的表格冲突已排除。

## 取证与排除说明

- 同一批图、同一权重和同一份预测的衍生结果可以解释不同问题，不算独立重复。正文按可区分的现象归并，数据下载、环境验收、仅缓存与无评分输出不单列为性能发现。
- 第 3 层后全槽等价核对与 D64 整图参照见 [46](../experiments/runs/20261228T201746Z-ad4971e5c801/) [57](../experiments/runs/20261228T202248Z-3df3133b40c6/)。分组、图像准备及训练与探针缓存见 [48](../experiments/runs/20261228T201819Z-c535523b0ec1/) [49](../experiments/runs/20261228T201823Z-53acceaf44f2/) [50](../experiments/runs/20261228T201838Z-ed9ad8f4c1fd/) [51](../experiments/runs/20261228T201916Z-b4c578b29898/) [55](../experiments/runs/20261228T202216Z-cc1e1d4806a3/) [65](../experiments/runs/20261228T203136Z-0ab05c47368f/) [68](../experiments/runs/20261228T204411Z-ce94cd15215d/)。
- D256 入口与导出核对见 [8](../experiments/runs/20261228T193701Z-b721a4911356/) [9](../experiments/runs/20261228T193721Z-5d73740b9e10/) [10](../experiments/runs/20261228T193744Z-57cdbf28ebe3/) [11](../experiments/runs/20261228T194007Z-f4f8a64bcb89/) [12](../experiments/runs/20261228T194208Z-88fe558f5db5/) [44](../experiments/runs/20261228T194819Z-f2c6531421e3/)。留出分片仅纳入 [52](../experiments/runs/20261228T201933Z-cb304f9c7096/) [60](../experiments/runs/20261228T202359Z-63e758e1fa7a/) [63](../experiments/runs/20261228T202838Z-79d040555905/) [66](../experiments/runs/20261228T203355Z-8d892ab11492/) [67](../experiments/runs/20261228T204343Z-557bae2757a4/) [82](../experiments/runs/20261228T205342Z-11cd0c87e610/) [84](../experiments/runs/20261229T000423Z-f62f7c801576/) [85](../experiments/runs/20261229T000942Z-3252a322d69e/) [86](../experiments/runs/20261229T001505Z-f4a3672e2101/)，中断分片按 X06 排除。历史源码恢复见 [独立核验说明](recovery-history/README.md)。
- 现象编号 F、异常编号 X 只用于本清单。名次变化、局部损伤、未达阈值与程序失败分开记录。全文不对候选改进方向排序。
