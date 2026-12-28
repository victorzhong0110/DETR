# DETR 第一、二阶段实验记录

[原设计](DETR-low-cost-experiments.md) · [固定文献证据](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md) · [逐次运行索引](#runs) · [复核方法](#rebuild)

**最值得追踪的是两件不同的事。** 第 3 层已经命中、到第 6 层又漏掉的目标只有 28 个，两层都没命中的有 358 个。只改末层排名能影响前一类中的一部分。另一个更明确的现象是分箱校准会把大量分数压到同一数值，仅恢复箱内排序就能挽回几乎全部的全局分箱 AP 损失。

这是单个公开模型的开发集筛查。42 次登记中 40 次完成、2 次失败，两个失败都有独立重试。全部 42 条都保留，工程运行、失败、文献证据和模型读数分开。使用 256 张 COCO val2017 原图、1,861 个有效非 crowd 标注。264 次整图前向，0 次参数更新。没有使用第 257 张以后的图像做推理，也没有打开 V4000 做确认。**结果不能外推到所有 DETR 变体。**

## 第一阶段 · 已有证据可以解决什么

E00 与 E15 用固定版文献对照稿中保存的原表转录值复算，在运行中核对对应段落是否含这些值，记录单元格、上下文和差。没有重新下载全部论文或重训论文模型。既有三条工程记录没有可复用的检测结果。

|问题|同表对照|该对照允许的判断|
|---|---|---|
|Q13 · H06/H12|S06 表 6，分层减同 1,800 查询基线为 +1.5、+1.3、+0.9。减分支方案为 −0.3、+0.3、0.0|“分层监督降精度”依赖参照行。仅 12 轮相对分支为负|
|Q14 · A1/A2/A11|R32 表 1，25.8→31.0 是 +5.2 AP50。R35 同尺度切片收益在 1280 和 2048 为 +1.34、+0.38 AP|不能把 AP50 与 AP 合并，也不能把两种强度的整图基线混用|
|Q15 · H07/H08|R53 表 1 相对仅关 Split 的增益在两数据集 +2.4、+0.4，附表 7 同 K 换空间去重均为 0。N18 表 S9 换密度排序两档均 +0.4，交互 0|查询数量、分配方式与排序分别计。两种排序规则不同|
|Q35 · H04/H11|N53 表 5 固定关系模块关、开，VFL 分别 +1.0、+0.9，交互 −0.1|仅关系模块开关不足以解释与 S08 异号|
|Q34 · H12/A12|N19 的 −1.42→+1.16、R31 的 −1.36→+0.45、N32 的 +1.3→−1.8|三个独立的差中差分别为 +2.58、+1.81、−3.10。缺逐图方差，仅确认报告值异号|

## 第二阶段 · 冻结模型

沿用设计的 SHA-256 顺序，先同 8 图比较标准末层与逐层入口，再按可用进度分 88、80、80 张续算。全程 CPU、4 个 Torch 线程、FP32、单图、原版验证变换、非 DC5 R50、严格加载。两入口的末层框、分数、类别、logits 最大差均为 0。逐图核对下载指纹、标注尺寸和文件编号。各段纯模型前向约 12.84、12.36、134.14、113.57、117.61 秒。仅为本次记录，不是部署时延。

### 1. 末层平均更好，部分实例退化

主比较按每图跨类前 50 槽、同类、IoU ≥ 0.50 先最大化命中数，再最大化 IoU。每个目标最多计一次。独立重算核对逐图结果，未发现能改变第 3、6 层命中集合的等价最优解。

|GT 尺寸|两层都命中|只第 3 层|只第 6 层|两层都漏|第 3 层命中后的回退率|
|---|---:|---:|---:|---:|---:|
|小|456|21|26|263|4.40%|
|中|568|5|15|66|0.87%|
|大|404|2|6|29|0.49%|
|合计|1,428|28|47|358|**1.92%**|

- 28 个回退来自 25 张图，分母 1,456。末层净增 19 个。15 个恢复到全部 100 槽后仍可同类覆盖，1 个需放宽类别，12 个在末层没有合格几何框。分别来自 14、1、11 张图，组间图像可重叠。三个原因分组都未达到 20 个独立事件图，不排名因果强弱。小目标拆分属于事后探索。
- 对 **末层仍正确** 的 1,539 个全槽匹配，569 个曾在早期同槽对同一 GT 同时有更高的真类分和 IoU，比例 36.97%。这里用最大配对与严格 IoU > 0.50。这个比例不代表漏检率，也不能与另一模型的 51.4% 当作同协议复现实验。
- H10 的逐例最优版本受到反例限制。它不能回答怎样蒸馏。第 2 层早退读数也不能替代重新训练 2 层解码器。两个端点都漏的 358 个目标仍可能在中间层或排名 51–100 出现。

以下表格把官方评估器的 AP、AR 乘 100，原始 JSON 保留 0–1 量纲。独立命中数是额外诊断，与官方分数贪心匹配不同。

|层|AP|AP50|AP75|小目标 AP|同类独立命中 / 1,861|
|---|---:|---:|---:|---:|---:|
|1|38.23|57.85|40.45|18.11|1,475|
|2|43.21|62.38|45.59|22.62|1,504|
|3|45.26|64.69|47.05|23.10|1,520|
|4|46.16|65.57|47.58|24.01|1,521|
|5|46.39|65.98|48.14|24.15|1,538|
|6|46.72|66.14|48.67|24.64|1,539|

### 2. 去重能减掉许多框，整体 AP 变化很小

|末层配置|AP|AP50|AR100|重复候选|原双命中近邻受损 / 575|
|---|---:|---:|---:|---:|---:|
|100 槽原样|46.72|66.14|60.81|5,842|0|
|同类 NMS 0.7|46.81|66.66|59.01|1,319|5|
|同类 NMS 0.8|46.87|66.48|59.72|2,227|0|
|跨类前 10|41.07|55.99|46.09|413|281|
|跨类前 30|45.52|64.30|54.75|1,710|84|
|跨类前 50|46.42|65.76|57.94|3,018|37|

Q04 的预定主对照 0.7 相比无 NMS 提升约 0.09 AP，AR100 同时下降约 1.81 点。0.8 的 AP 变化约 +0.15。两项均未达到 0.5 点的采用门槛，不据此称统计等效。重复数包含全部低分槽，不能当作用户可见误报数。Q33 这里只变更输出上限，未减少解码器计算。

### 3. 分数校准与检测排序可以分离

前 128 图拟合或选择阈值，只在后 128 图评价。校准标签固定于原排序，忽略 crowd，评价 AP 重新匹配。原始 AP 基线与全 256 图不同。

|分数处理|AP|ECE|同类跨图排序正确率|实际误报/图|阈值召回|
|---|---:|---:|---:|---:|---:|
|原始|50.175|0.06696|98.39%|0.492|52.34%|
|严格单调|50.175|0.09399|98.39%|0.492|52.34%|
|全局分箱|45.620|0.00198|97.15%|0|0%|
|预测尺寸分箱|46.439|0.00331|97.55%|0.375|23.72%|

原始分数与严格单调变换得到相同 AP，ECE 却变化。全局分箱只剩 10 个分值。按每图至多 0.5 次误报的开发目标，以第 65 个负例分数为严格下界，整箱并列使全局方案拒绝所有候选。零召回说明这条离散阈值规则失效。各臂实际误报不等，不能读作严格相同误报下的性能差。

**事后补做的并列对照。** 固定分箱结果的优先顺序，仅在箱内按原始分数重排。全局分箱 AP 恢复至 **50.171**，尺寸分箱只恢复至 **47.832**。前者提示原排名被压平可解释大部分损失，后者仍存在跨箱次序变化。此处用序位值评 AP，不能把原分箱的低 ECE 同时记到序位值上。对应 Q23、H11、A10、A11。

### 4. 改变监督定义会改变多少配对

- **H01。** 按图累计取整隐藏 186 个真值。随机种子 42、137、2027 下分别有 178、179、179 个原正槽转为负项且真类梯度反向。相同名额优先删小框为 180。该结果部分来自交叉熵本身的定义。它量化改配能否吸收删标，不能推断真实漏标率、训练损害或哪种删标更差。日志保存的是未归一化的单槽加权梯度。
- **Q16。** 同一组框，细类命中 1,539，按 COCO 上位类重评 1,558，忽略类别 1,595。合并类别只改变判对条件。不能把增加的 19 个算作检测器改进。
- **H04/H05。** 按分类、归一化框 L1、负 GIoU 的 1/5/2 代价，逐一禁用最优边再匹配。253 张含有效目标的图里没有发现总差小于 10⁻¹⁰ 的并列。每个改配目标的代价差下四分位 0.03937、中位 0.23554。这里选择总差最低的备选后再除以改配数。没有计算训练步后的优劣。
- **H03。** 固定预测，仅扰动有效标注，裁至图边界。AP50 相对稳定，严格定位指标更敏感。框变动时按面积比同步缩放面积字段，未重标真实轮廓。

|标注|改配 / 1,861|AP|AP50|AP75|
|---|---:|---:|---:|---:|
|原样|0|46.72|66.14|48.67|
|左移框宽 5%|66|42.40|65.85|47.16|
|右移框宽 5%|71|41.13|65.99|44.99|
|中心不变放大 5%|58|43.90|66.18|47.76|
|中心不变缩小 5%|62|42.47|65.47|46.60|

## 解释边界与停点

当前最有支持的结论是校准误差不能单独代表检测可用性，以及末层平均领先不保证对每个 GT 的同槽预测都更好。若后续研究小目标，需分别统计持续漏检和已有候选失去排名，二者分母差异很大。本轮无新增训练、无完整验证集排名、无跨模型确认。小分组只做描述，没有扩至 1,000 张或进入第三阶段。没有把 D256 的点估计当作统计确认，也没有进行真实人工复标。

<a name="rebuild"></a>

## 复核方法与异常

1. 从仓库根目录运行 `python3 ledger.py verify`、`python3 ledger.py index`、`python3 ledger.py query`。先查每个编号中的 plan、start、inputs、outputs、streams、end 和 notes。运行时间由记录器写入 UTC，本地与服务器显示可能不同。
2. 外部权重、图像和标注由合法持有者保存。权重哈希以 e632da11 开头，完整哈希写入脚本和输入清单。官方整包与逐图请求遇到 503，使用 merve/coco 镜像的原文件名。见 acquire 的逐请求日志和 manifest，验证了尺寸与本次文件指纹，未与另一份官方副本交叉校验。运行前的网络可用性探测及依赖安装不计为研究运行。安装日志另存于 docs。原表摘录源文件由文首固定提交取得。
3. 复算无需下载图像或权重。准备与清单一致的 instances_val2017.json 到仓库同级 data/ann2.json。按所选编号的 plan.json 复制为新的独立计划并提交，以 `python3 ledger.py run --sync --parent 原编号 --plan 新计划路径 -- python3 stage.py replayflow` 为例。其他模式照对应 start.json 的 argv。只读原始缓存，禁止覆盖历史输出。每份 .npy 为 [层,100,96]，前 92 个值为含背景的 logits，后 4 个为归一化中心和宽高。文件名为三位零基划分序号。参考入口仅有末层。
4. 两个失败均完整保留。NMS 首次把列表用于向量索引，修正后重跑。并列分析首次遍历到 D256 后未找到第 257 张缓存而退出，重试限定为下标 128–255。一次重试计划生成时文件名不符，在运行登记前停止并修复。历史并列分析的排名数组与进程 rank 字段同名，第一次重建索引失败。现保留原 JSON，384 条对应事件的 SQLite 进程号存为 NULL，后续写入 rank_scores。含兼容性测试的 10 项工程验收全部通过。
5. 当前工作树无可用 Git 推送凭据，按仓库离线流程先在本地 Git 逐次登记、封存、追加解释，再通过 GitHub 接口同步并比对对象。[本地提交与恢复说明](phase-history/README.md)保留原始运行的版本关系。模型运行和文件获取使用独立工作树，共享同一个固定清单，合并后统一验真。仓库原有三个编号 20261228T021643Z-7ccf07eba60e、20261228T021832Z-9939a9ad4811、20261228T021852Z-8b7530e003da 仅为既有记录器与依赖检查，全部排除。

<a name="runs"></a>

## 逐次运行索引

下表链接到原始目录。完成的分析均为开发集证据，标为 inconclusive 表示尚不足以确认跨设置结论。工程和缓存记录不单独计作方法收益，失败记录不纳入效果计算。

|运行编号|任务|进程状态|研究处理|
|---|---|---|---|
|[20261228T193550Z-e19f136dcbcf](../experiments/runs/20261228T193550Z-e19f136dcbcf/)|select|completed|engineering|
|[20261228T193551Z-f5fd3daf8631](../experiments/runs/20261228T193551Z-f5fd3daf8631/)|acquire|completed|engineering|
|[20261228T193653Z-84b59fce3dd0](../experiments/runs/20261228T193653Z-84b59fce3dd0/)|audit|completed|inconclusive|
|[20261228T193653Z-ca5d22fb78a8](../experiments/runs/20261228T193653Z-ca5d22fb78a8/)|interaction|completed|inconclusive|
|[20261228T193701Z-b721a4911356](../experiments/runs/20261228T193701Z-b721a4911356/)|reference|completed|engineering|
|[20261228T193721Z-5d73740b9e10](../experiments/runs/20261228T193721Z-5d73740b9e10/)|check|completed|engineering|
|[20261228T193744Z-57cdbf28ebe3](../experiments/runs/20261228T193744Z-57cdbf28ebe3/)|export|completed|engineering|
|[20261228T194007Z-f4f8a64bcb89](../experiments/runs/20261228T194007Z-f4f8a64bcb89/)|export|completed|engineering|
|[20261228T194208Z-88fe558f5db5](../experiments/runs/20261228T194208Z-88fe558f5db5/)|export|completed|engineering|
|[20261228T194417Z-802e864d276b](../experiments/runs/20261228T194417Z-802e864d276b/)|replayflow|completed|inconclusive|
|[20261228T194419Z-9d13bcd6c50f](../experiments/runs/20261228T194419Z-9d13bcd6c50f/)|replaylayer6|completed|inconclusive|
|[20261228T194423Z-167ed3ed9b48](../experiments/runs/20261228T194423Z-167ed3ed9b48/)|replaynms7|failed|invalid|
|[20261228T194510Z-7b3ad6cac7f3](../experiments/runs/20261228T194510Z-7b3ad6cac7f3/)|replaynms7|completed|inconclusive|
|[20261228T194515Z-74b24cc41c2c](../experiments/runs/20261228T194515Z-74b24cc41c2c/)|replaynms8|completed|inconclusive|
|[20261228T194520Z-e1915c8191c6](../experiments/runs/20261228T194520Z-e1915c8191c6/)|replaycalraw|completed|inconclusive|
|[20261228T194523Z-f5c9418944d1](../experiments/runs/20261228T194523Z-f5c9418944d1/)|replaycalmono|completed|inconclusive|
|[20261228T194527Z-23e31ab0889d](../experiments/runs/20261228T194527Z-23e31ab0889d/)|replaycalglobal|completed|inconclusive|
|[20261228T194531Z-68d5cf9e15bb](../experiments/runs/20261228T194531Z-68d5cf9e15bb/)|replaycalsize|completed|inconclusive|
|[20261228T194535Z-9626cf03d142](../experiments/runs/20261228T194535Z-9626cf03d142/)|replaygap|completed|inconclusive|
|[20261228T194537Z-88c94a5444f6](../experiments/runs/20261228T194537Z-88c94a5444f6/)|replaycoarse|completed|inconclusive|
|[20261228T194540Z-052065de08a0](../experiments/runs/20261228T194540Z-052065de08a0/)|replayrandom42|completed|inconclusive|
|[20261228T194542Z-0600a0e9d6d7](../experiments/runs/20261228T194542Z-0600a0e9d6d7/)|replayrandom137|completed|inconclusive|
|[20261228T194545Z-7416233ac0fc](../experiments/runs/20261228T194545Z-7416233ac0fc/)|replayrandom2027|completed|inconclusive|
|[20261228T194547Z-cf3e44129d80](../experiments/runs/20261228T194547Z-cf3e44129d80/)|replaysmall|completed|inconclusive|
|[20261228T194549Z-ccd7f5d7c527](../experiments/runs/20261228T194549Z-ccd7f5d7c527/)|replayleft|completed|inconclusive|
|[20261228T194554Z-35f34092c86d](../experiments/runs/20261228T194554Z-35f34092c86d/)|replayright|completed|inconclusive|
|[20261228T194559Z-480372456c5b](../experiments/runs/20261228T194559Z-480372456c5b/)|replaygrow|completed|inconclusive|
|[20261228T194603Z-6033e6aaead6](../experiments/runs/20261228T194603Z-6033e6aaead6/)|replayshrink|completed|inconclusive|
|[20261228T194607Z-c8c7565bf025](../experiments/runs/20261228T194607Z-c8c7565bf025/)|replaylayer1|completed|inconclusive|
|[20261228T194612Z-0ba7cbb9e1e0](../experiments/runs/20261228T194612Z-0ba7cbb9e1e0/)|replaylayer2|completed|inconclusive|
|[20261228T194616Z-f2f6c5c463f8](../experiments/runs/20261228T194616Z-f2f6c5c463f8/)|replaylayer3|completed|inconclusive|
|[20261228T194621Z-863d4001f078](../experiments/runs/20261228T194621Z-863d4001f078/)|replaylayer4|completed|inconclusive|
|[20261228T194625Z-3e4431e6cbee](../experiments/runs/20261228T194625Z-3e4431e6cbee/)|replaylayer5|completed|inconclusive|
|[20261228T194629Z-e2b6b75f1a5e](../experiments/runs/20261228T194629Z-e2b6b75f1a5e/)|replaytop10|completed|inconclusive|
|[20261228T194632Z-81571d6e640b](../experiments/runs/20261228T194632Z-81571d6e640b/)|replaytop30|completed|inconclusive|
|[20261228T194635Z-7f788f544bcf](../experiments/runs/20261228T194635Z-7f788f544bcf/)|replaytop50|completed|inconclusive|
|[20261228T194639Z-e52d8fbb364a](../experiments/runs/20261228T194639Z-e52d8fbb364a/)|review_run.py|completed|inconclusive|
|[20261228T194730Z-aae40dd0b393](../experiments/runs/20261228T194730Z-aae40dd0b393/)|tie.py global|failed|invalid|
|[20261228T194753Z-637263b62c5c](../experiments/runs/20261228T194753Z-637263b62c5c/)|tie.py global|completed|inconclusive|
|[20261228T194757Z-a79c95cd1396](../experiments/runs/20261228T194757Z-a79c95cd1396/)|tie.py size|completed|inconclusive|
|[20261228T194819Z-f2c6531421e3](../experiments/runs/20261228T194819Z-f2c6531421e3/)|verify_screen.py|completed|engineering|
|[20261228T194954Z-896cc3cf7009](../experiments/runs/20261228T194954Z-896cc3cf7009/)|unittest|completed|engineering|
