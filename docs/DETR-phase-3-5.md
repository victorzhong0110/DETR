# DETR 第三至第五阶段实验记录

[文献分歧](https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md) · [分支设计](DETR-low-cost-experiments.md) · [前两阶段](DETR-phase-1-2.md) · [训练与确认判据](../confirm.md) · [完整运行索引](#runs)

**可以更准确地解释置信分数，但没有多检出目标。** 在预留的 4,000 张图上，三个种子的校准误差从 0.06627 降至 0.00753–0.01108。检测 AP 均为 42.4294。最值得进一步区分的是查询之间如何交流和注意力分支如何更新本槽，这两种干预造成的 AP 损失差距很大。

本轮新增 45 条记录，44 条完成，1 条中断并关联重跑。工程记录和探索性结果保留在文末。完整实验库共 90 条，含先前工程记录。

## 选择依据与解释范围

上一轮有 15 个回退目标的合格框仍在末层，但跌出前 50。恢复全局分箱内排序又能挽回几乎全部 AP 损失。因此本轮分别检查了集合选择、局部重看、查询间通信和改变监督。选择**保留原排序的全局评分校准**进入确认。选择依据在训练和留出集评分前提交。各分支问题沿用原报告编号。

在 CPU 上使用 COCO 2017、标准 DETR-R50 非 DC5、FP32、batch 1 推理，不改变公开权重。每张图 100 个槽，验证变换 800/1333。训练与评估只共享冻结部分。第四阶段确实更新了分类器副本和评分头。第五阶段的确认对象是选出的评分头。没有从头重训 DETR、用单一模型复现 35 项文献主张或确认跨架构迁移。所有 AP、AR 以点为单位，ECE、BCE 保留原量纲。

## 第三阶段 · 哪些干预能保住已有目标

### E05　查询越分散，命中就越多吗

Q15、Q33，H07、H08、A6。前 8 图全槽验收通过后，前 64 图在第 3 层输出后真实切片隐藏状态和查询位置，重跑第 4–6 层。比较同一 K、同一模型、同一图像。独立覆盖按同类 IoU ≥ 0.50 优先最大化不重复命中数。原双命中近邻共 127 对，重复项包含低分候选。

|保留方式|末层命中 / 417|重复候选|原双命中近邻受损|AP|小目标 AP|
|---|---:|---:|---:|---:|---:|
|全部 100|361|1,580|0|53.00|31.11|
|分数前 50|342|819|16|51.15|29.59|
|同类去重至 IoU 0.7，再补足 50|341|525|14|51.23|30.97|

**去重没有提高独立覆盖。** 同 K 时少 294 个重复候选，少命中 1 个目标，差约 −0.24 个百分点，未达到预定 +1 个百分点。两种方法都低于全部槽。小目标 AP 的差异是次要、探索性读数。没有把早删槽当成原生两阶段初始化，也没有由此断言可变查询训练无效。按停止条件不继续扫 K。

### E06　禁止查询交流与屏蔽整条注意力路径的影响不同

Q17、H02、H08。前 32 图含 221 个目标，62 个原双命中近邻对。仅干预后 3 层，保持残差与归一化。自注意力仅看同槽时仍有值投影和输出投影，输出置零时只剩其余路径。随机损伤的三个 QKV 输入投影分别用固定随机流。

|配置|独立命中|重复候选|近邻受损|AP|AR100|
|---|---:|---:|---:|---:|---:|
|原始|190|889|0|57.31|67.36|
|只看同槽|180|1,346|9|50.40|65.85|
|自注意力输出置零|182|959|9|56.05|65.05|
|随机置零约 30% QKV 投影权重|186|1,103|4|57.21|67.03|

只看同槽比原始低 6.90 AP，整条输出置零低 1.26，局部损伤低 0.10。这表明把三种干预合并成“删除自注意力”会丢失信息。重复增多同时伴随覆盖损失，无法从这些数据唯一识别自注意力的功能。仅一个随机损伤配置，近邻分母也不足 100。未测试重新训练后的结构。

### E04　小目标从局部重看中获得多少帮助

Q14、Q20、Q32，A1、A2。沿用同一批 64 图。各组均执行逐类 NMS 0.7 和跨类前 100 限额。低分辨率图按分数 ≥0.1 的候选中心计数，从四个角窗中取密度最高者，窗口宽高分别约为原图的 5/9。回投坐标再合并。

|输入|独立命中|AP|小目标 AP|大目标 AP|AR100|
|---|---:|---:|---:|---:|---:|
|G1 整图 800/1333|361|52.95|31.00|68.21|63.23|
|G0 整图 480/800|327|44.98|14.17|65.45|56.26|
|G0 加一块 640/1067|345|44.03|18.93|59.02|58.04|

相对低分辨率整图，局部重看多命中 18 个目标，小目标 AP 提高 4.76 点，大目标 AP 损失 6.43 点。相对强整图基线，小目标 AP 仍低 12.07 点，总 AP 低 8.92 点，未达到继续扩大切片的条件。两次调用与一次调用的名义像素接近，未作同机交替计时，不声称时延等价。没有把选择器和额外像素的收益拆开。

## 第四阶段 · 哪些因素值得继续训练

### E07　当前最优指派和单步学习质量

Q26、H04、H05。输入为 T512 前 32 张，按 4 张分 8 批。保留原框和隐藏特征，按原分类代价、5 倍 L1、2 倍负 GIoU 做匹配。逐条禁用已选边，取总成本最低的其他匹配，再除以改配目标数。正差下四分位为 0.13517，共 8 张符合近似平局，分布在 5 个批次。

每个批次均重置原始模型分类头副本与优化器，只更新一次分类器。独立探针每批 16 张，自由重配后统一计算 CE + 5 L1 + 2 GIoU。下表是步后减步前，负值为下降。

|训练监督|8 批平均损失变化|
|---|---:|
|原始匈牙利匹配|−0.00006563|
|近似平局时改用次优|−0.00007591|
|最优和次优各半|−0.00007119|

次优相对原指派仅相差约 −0.00001029。三批没有任何干预。**不足以判断哪种监督更利于完整训练。** 这里未更新框回归和解码器，也未直接测跨训练步指派稳定性。每批 state 文件第一维依次为更新后参数、原梯度、裁剪梯度、AdamW 一阶和二阶矩，分类器偏置并入末列。可按外部权重恢复初始化。

### Q23　怎样降低概率误差，同时保留排序

H11、A10、A11。沿用训练清单前 512 图为 T512，后 128 图为 P128。冻结检测器，训练目标为原排序下同类 IoU ≥ 0.50 的贪心真阳性，排除仅落入同类 crowd 的未命中项。每个有效槽等权。这里估计的是这个判定规则下的命中概率，不等同于目标存在概率或 IoU 本身。

对原始分数 p 输出 sigmoid(exp(w) × logit(p) + b)。比较 b 固定为 0 和可学习两种情况。斜率恒正，理论上严格保序。两臂各做 8 步工程验收后重置，32 步检查均通过，再接到 128 步。仅依据 P128 的 BCE 和 ECE 选出带偏置模型。另以两个独立种子训练所选模型。按每步 4 图、完整 128 步计算，每个完整训练仅一次遍历 T512。优化器细节、阈值及统计判据见事前约定。

|P128 探针|种子|ECE|BCE|
|---|---:|---:|---:|
|原始|—|0.059572|0.119386|
|仅正斜率|42|0.057965|0.119361|
|正斜率与偏置|42|0.006243|0.057313|
|正斜率与偏置|137|0.005954|0.057299|
|正斜率与偏置|2027|0.006619|0.057592|

P128 的 12,368 个有效槽只供筛选与阈值设定。三个模型学得的偏置都约为 −2.08。公开权重已经见过 COCO 训练数据，因此 P128 不能作为独立确认。该变换属于标准单调逻辑校准，不能仅凭结果主张方法原创。

## 第五阶段 · 留出集确认

在 COCO val2017 预定顺序的后 4,000 张图上，每图 100 个槽。共 400,000 项，其中 388,973 项进入校准统计。每个种子使用同一份原始预测。官方 COCOeval 另按自己的规则处理全部预测和 crowd。先缓存原始预测，等评分头、阈值与方案锁定后才对照留出标注。没有按留出结果继续选参数。

ECE 把得分分成十个等宽区间，按区间内候选数加权，计算平均得分与实际命中率之差的绝对值。越小表示在这个分箱和候选定义下，两者越接近。BCE 为二元交叉熵。区间来自按图配对重抽 2,000 次、每次重算两侧 ECE 后取差的百分位数。

|评分方式|ECE|ECE 降幅及 95% 区间|BCE|AP|小目标 AP|AR100|阈值|
|---|---:|---|---:|---:|---:|---:|---:|
|原始|0.066266|基线|0.152987|42.4294|20.9068|57.6036|0.937511|
|42|0.007533|0.058733 [0.056477, 0.061176]|0.082627|42.4294|20.9068|57.6036|0.620094|
|137|0.008582|0.057684 [0.055456, 0.060091]|0.083191|42.4294|20.9068|57.6036|0.636478|
|2027|0.011083|0.055183 [0.053024, 0.057529]|0.084976|42.4294|20.9068|57.6036|0.677052|

**三组均通过预设判据。** 每组区间下界均超过 0.01。按原始唯一分数升序检查，三个变换中相邻得分不再严格递增的次数均为零。三组共享图像和检测器，区间反映图像重抽的不确定性，不能视为三份独立测试集。种子 42 也参加了开发。

**误报预算没有直接迁移。** 在 P128 上取负例第 65 高的原始分，严格大于它才保留，每图最多平均 0.5 个误报。将同一阈值按三组函数分别映射，V4000 的逐槽决策变化均为 0。四组都得到 15,355 个真阳性、2,962 个误报，28,795 个非 crowd 目标中的召回率为 53.33%，每图误报为 0.7405。该召回率按固定阈值与 IoU 0.50 计算，与表中的 AR100 不同。不能用全局 ECE 下降保证高分段达到指定误报率。

本轮只支持该公开权重、该候选定义及本次划分上的校准改善。公开权重的开发过程可能使用过 val2017。若以检测精度为论文目标，保留校准器作为对照，优先验证自注意力干预造成的差异是否随样本及重训练持续存在。当前证据不足以宣称提出了能提高 AP 的新算法。

### 纳入与排除

- 九个完成的留出分片恰好覆盖 [0,4000)，逐图核对编号、照片 SHA-256 和缓存索引。基线和三个已锁定的训练种子全部纳入。训练、探针、工程验收、局部干预和其他分支不进入主检验。
- [中断记录](../experiments/runs/20261228T210313Z-72e126c27610/) 保留三个进程的 134、138、138 条进度事件。未写出完整预测，整段排除。[关联重跑](../experiments/runs/20261229T000423Z-f62f7c801576/) 沿用原 600 张图，无替换。确认前的[检查报错](confirm-preflight.log)源于把分片数写成 10，尚未计算留出指标。提交 e10063e 改为九段并逐索引校验覆盖。
- 复用前轮的[划分](../experiments/runs/20261228T193550Z-e19f136dcbcf/)、[前 8 图](../experiments/runs/20261228T193721Z-5d73740b9e10/)和[后 56 图](../experiments/runs/20261228T193744Z-57cdbf28ebe3/)作为第三阶段输入。前轮其他记录见前两阶段报告，不并入确认统计。
- 成本按调用分列。E05 为 8 次验收和 128 次切片干预，E06 为 96 次，均重算前缀。E04 追加 64 次低分整图和 64 次局部。训练与探针缓存 640 图，留出缓存 4,000 图，中断的 410 条事件另记。分类器共 24 个独立单步，评分头共 528 步，含两次 8 步验收。未启动额外 K、其他窗口选择器或 E08–E14 的其余可选训练与迁移分支。浅层特征和动态融合仍未检验。

### 复核与复跑

按[本地历史恢复说明](phase-next-history/README.md)查找每次 start.json 的 source_commit。先在完整归档执行以下命令，再按索引读取各 outputs/summary.json 与日志。AP、AR 从原始比例乘 100，显示值有舍入。确认目录保留逐图事件、逐槽分数、基线标签及有效掩码、各次重抽差值。训练目录保留各步轨迹。

```bash
python3 ledger.py verify
python3 ledger.py index
python3 ledger.py query "select id,status,argv from runs order by id"
```

复跑时用对应源提交中的脚本，按 plan.json 和 inputs.jsonl 恢复外部材料，核对权重和图像指纹。不同工作树中的缓存脚本有版本差异。保留原记录，复制计划为新名称并提交，按 start.json 的 argv 用 ledger.py run --parent 关联原编号。不要在已有历史上重新执行批量建计划脚本。图像、标注和检测器权重未再分发。

<a name="runs"></a>

## 运行索引

|运行编号|配置|进程状态|处理|
|---|---|---|---|
|[20261228T201746Z-ad4971e5c801](../experiments/runs/20261228T201746Z-ad4971e5c801/)|tail.py identity|completed|engineering|
|[20261228T201806Z-93b9474fb853](../experiments/runs/20261228T201806Z-93b9474fb853/)|tail.py top|completed|inconclusive|
|[20261228T201819Z-c535523b0ec1](../experiments/runs/20261228T201819Z-c535523b0ec1/)|acquire_next.py split|completed|engineering|
|[20261228T201823Z-53acceaf44f2](../experiments/runs/20261228T201823Z-53acceaf44f2/)|acquire_next.py hold|completed|engineering|
|[20261228T201838Z-ed9ad8f4c1fd](../experiments/runs/20261228T201838Z-ed9ad8f4c1fd/)|acquire_next.py train|completed|engineering|
|[20261228T201916Z-b4c578b29898](../experiments/runs/20261228T201916Z-b4c578b29898/)|frozen.py train [0,64)|completed|engineering|
|[20261228T201933Z-cb304f9c7096](../experiments/runs/20261228T201933Z-cb304f9c7096/)|fanout.py hold [0,100)|completed|engineering|
|[20261228T201954Z-fe45fc6fe10c](../experiments/runs/20261228T201954Z-fe45fc6fe10c/)|tail.py distinct|completed|inconclusive|
|[20261228T202156Z-ee754473ebe6](../experiments/runs/20261228T202156Z-ee754473ebe6/)|tail.py self|completed|inconclusive|
|[20261228T202216Z-cc1e1d4806a3](../experiments/runs/20261228T202216Z-cc1e1d4806a3/)|frozen.py train [64,256)|completed|engineering|
|[20261228T202239Z-c7883d0185a5](../experiments/runs/20261228T202239Z-c7883d0185a5/)|region.py base32|completed|inconclusive|
|[20261228T202248Z-3df3133b40c6](../experiments/runs/20261228T202248Z-3df3133b40c6/)|region.py base64|completed|inconclusive|
|[20261228T202257Z-4cd55864851f](../experiments/runs/20261228T202257Z-4cd55864851f/)|region.py full|completed|inconclusive|
|[20261228T202303Z-c2462b650db8](../experiments/runs/20261228T202303Z-c2462b650db8/)|region.py low|completed|inconclusive|
|[20261228T202359Z-63e758e1fa7a](../experiments/runs/20261228T202359Z-63e758e1fa7a/)|fanout.py hold [100,200)|completed|engineering|
|[20261228T202406Z-2ded6c9616aa](../experiments/runs/20261228T202406Z-2ded6c9616aa/)|region.py density|completed|inconclusive|
|[20261228T202744Z-054c42ab6dab](../experiments/runs/20261228T202744Z-054c42ab6dab/)|tail.py zero|completed|inconclusive|
|[20261228T202838Z-79d040555905](../experiments/runs/20261228T202838Z-79d040555905/)|fanout.py hold [200,400)|completed|engineering|
|[20261228T202850Z-b937ce0a7a06](../experiments/runs/20261228T202850Z-b937ce0a7a06/)|tail.py damage|completed|inconclusive|
|[20261228T203136Z-0ab05c47368f](../experiments/runs/20261228T203136Z-0ab05c47368f/)|frozen.py train [256,512)|completed|engineering|
|[20261228T203355Z-8d892ab11492](../experiments/runs/20261228T203355Z-8d892ab11492/)|fanout.py hold [400,1000)|completed|engineering|
|[20261228T204343Z-557bae2757a4](../experiments/runs/20261228T204343Z-557bae2757a4/)|fanout.py hold [1000,1600)|completed|engineering|
|[20261228T204411Z-ce94cd15215d](../experiments/runs/20261228T204411Z-ce94cd15215d/)|frozen.py train [512,640)|completed|engineering|
|[20261228T205035Z-74ff372f55c4](../experiments/runs/20261228T205035Z-74ff372f55c4/)|train-labels|completed|engineering|
|[20261228T205039Z-c37076e003a7](../experiments/runs/20261228T205039Z-c37076e003a7/)|score-temp-42-8|completed|engineering|
|[20261228T205044Z-463a2ef55e62](../experiments/runs/20261228T205044Z-463a2ef55e62/)|score-temp-42-32|completed|inconclusive|
|[20261228T205050Z-b6d1268dc4d2](../experiments/runs/20261228T205050Z-b6d1268dc4d2/)|score-temp-42-128|completed|inconclusive|
|[20261228T205055Z-8b805de82a47](../experiments/runs/20261228T205055Z-8b805de82a47/)|score-affine-42-8|completed|engineering|
|[20261228T205100Z-69621c29bb16](../experiments/runs/20261228T205100Z-69621c29bb16/)|score-affine-42-32|completed|inconclusive|
|[20261228T205106Z-b3a06c78bafc](../experiments/runs/20261228T205106Z-b3a06c78bafc/)|score-affine-42-128|completed|inconclusive|
|[20261228T205111Z-f6f6ac5248ec](../experiments/runs/20261228T205111Z-f6f6ac5248ec/)|score-select|completed|inconclusive|
|[20261228T205115Z-7c3773a660dc](../experiments/runs/20261228T205115Z-7c3773a660dc/)|score-affine-137-128|completed|inconclusive|
|[20261228T205121Z-01bcded694ff](../experiments/runs/20261228T205121Z-01bcded694ff/)|score-affine-2027-128|completed|inconclusive|
|[20261228T205126Z-c00fdf74cd62](../experiments/runs/20261228T205126Z-c00fdf74cd62/)|match-best|completed|inconclusive|
|[20261228T205133Z-be63bf8718cf](../experiments/runs/20261228T205133Z-be63bf8718cf/)|match-swap|completed|inconclusive|
|[20261228T205139Z-3e80311c3475](../experiments/runs/20261228T205139Z-3e80311c3475/)|match-mix|completed|inconclusive|
|[20261228T205342Z-11cd0c87e610](../experiments/runs/20261228T205342Z-11cd0c87e610/)|fanout.py hold [1600,2200)|completed|engineering|
|[20261228T210313Z-72e126c27610](../experiments/runs/20261228T210313Z-72e126c27610/)|fanout.py hold [2200,2800)|incomplete|invalid|
|[20261229T000423Z-f62f7c801576](../experiments/runs/20261229T000423Z-f62f7c801576/)|fanout.py hold [2200,2800)|completed|engineering|
|[20261229T000942Z-3252a322d69e](../experiments/runs/20261229T000942Z-3252a322d69e/)|fanout.py hold [2800,3400)|completed|engineering|
|[20261229T001505Z-f4a3672e2101](../experiments/runs/20261229T001505Z-f4a3672e2101/)|fanout.py hold [3400,4000)|completed|engineering|
|[20261229T002147Z-4b6952a51f43](../experiments/runs/20261229T002147Z-4b6952a51f43/)|confirm-0|completed|inconclusive|
|[20261229T002223Z-fdba8d9e3c81](../experiments/runs/20261229T002223Z-fdba8d9e3c81/)|confirm-42|completed|improved|
|[20261229T002254Z-adb660d663e6](../experiments/runs/20261229T002254Z-adb660d663e6/)|confirm-137|completed|improved|
|[20261229T002325Z-4ca4a7ad0ce7](../experiments/runs/20261229T002325Z-4ca4a7ad0ce7/)|confirm-2027|completed|improved|
