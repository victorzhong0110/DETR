# 低成本验证的证据与恢复方法

## P 阶段核验

[研究报告](../DETR-development.md) · [候选对照](../DETR-next.md) · [逐项复核](../DETR-P-review.csv) · [运行映射](../DETR-P-runs.csv)

以 `b517d7bd51cf273dce6c7825485524428b55d955` 的 82 条未决为分母。首份未封存登记在 `1ba274d2f0da4cff415bea398eafa039d9ee84c7`。P01 的计划和启动文件仍为当时字节。新工作区不可见旧容器进程和下载文件，封存时间是恢复操作时间。P00、P01R 引用原登记，不移植新退出码。所有新执行先提交独立计划和源码，再由记录器登记，推送确认后执行。P04 同步完成后外层调度命令出现路径错误，下一条尚未启动，见 [调度日志](P04-dispatch.log)。后续实验各用自己的登记。

P18 等待期间会话连接中断。原进程继续封存 P18、P19 和 P06s137，核对远端 a4adf24 后只启动其余计划。再次续接时，远端和本地均已到 ff29b27，原 P24 到 P15s2027both 保持封存。P06s42、P20、P30、P33 和 P34 五次执行失败分别由 P06s42R、P20R、P30R、P33R 和 P34R 接续。P31 首次尝试获取锁时 P30R 尚在同步，编号分配前已拒绝，见[调度日志](P31-dispatch.log)。实际 P31 只登记并启动一次。历史失败 N25o137aligned 在写输出前已结束，逐次表改指其封存清单，以免链接到 Git 不存储的空目录。

[共享机制分组](P-families.psv)把原 82 条逐项映射到七组，判定以每条原预测为准。表中的本轮方案列出实际条件对照和单列的 P34R 精度规划。P34 的非中心 t 概率计算失效，含异常前的中间值整次排除。P34R 保留原定 0.05 和全体 20 个有效批，独立积分检查 18 处数值。它不增加梯度观测。全量纳入和排除含工程输入及失败，以运行映射、总表和批注为准。

P32 针对独立检出时 M/N 输入检查里出现的 1,480 条缺失引用，按 291 个不同路径补齐。32 张开发图与训练子集清单直接从已核验副本恢复。原 T128、P128 图片、DC5 和 M09 由旧来源与散列核对。M09 只核对文件级 SHA-256 和 Git blob，不解析或使用任何记录。旧实验目录保持原状。未重新发布外部图片、外部表格或权重。下载记录、原网址、失败及散列见对应事件。换一台机器仅检出 Git 后，外部文件仍需在许可允许下按相同指纹恢复。

在仓库根目录使用 Python 3.12。运行环境逐条见 start.json，CPU PyTorch 2.7.1、torchvision 0.22.1、transformers 4.53.3、pycocotools 2.0.11。将 OpenBLAS、OMP 和 MKL 的线程数环境变量设为 1，脚本按计划设置 PyTorch 工作线程。复核脚本本身不启动实验。

```bash
python3 ledger.py verify
python3 ledger.py index
python3 ledger.py query 'SELECT status, count(*) FROM runs GROUP BY status'
python3 docs/validation-history/check_report.py
python3 docs/validation-history/render_final_checks.py
python3 docs/validation-history/check_p.py
```

最后一步核对 P 阶段计划原件、来源树、父记录、状态、输入前后散列、开发顺序和归档压缩块。未分发的外部材料会单报；复原原路径后可加 `--require-external`。历史 M、N 的 `check_inputs.py` 和 `check_caches.py` 仍分别使用原口径。工作副本复原时原图和外部权重依来源、许可与 SHA 获取，不将下载操作伪装成历史实验。重做实验从运行映射找源码和 plan，复制为新计划，关联原父编号，不能在原目录运行。

`*.000.b64` 等按编号拼接后 base64 解码、zlib 解压，内容是 NPZ。P03 的 layers 按层保存槽位 logits 及归一化框，quota 按各臂保存分数、类号与像素角点；state 为前缀。P06 的 grid 是 C4、C5、位置与网格宽度。P05 的 raw 为 RT logits、归一化框、候选索引及像素结果。各次重抽权重或样本索引均在相应运行下。P11、P19 的 step 是各段本地顺序，不能直接跨段拼接图号。P04 的 probe 读 N40，其中缓存名 128–255 映射到原 train 子集 512–639，而输出 image128–159 属于新 T32，不得混用。

P35 在 H[128,192) 从原像素提取未保存过的编码器输入。input0–63 各含 m、p、mask、shape。grid 事件保存每组格号、半径和随机平衡格。P36 的 s 后四位依次表示核心时相、近同步、中同步、远端交换。每图 16 个事件中有 12 套实际日程，重复项按 source 指向 raw0–63 对应 NPZ 内的完整预测。draw 为按图重抽权重，resamples 保存全样本及 2,000 次重抽的 16 组读数，effects 为配对效应。列依次为 AP、小目标宽松、全体宽松和严格命中。check_p.py 从格号重建全部日程，并核对直接交换只变动近中组的 1,024 个逐层对照。

`render_final_checks.py` 从 P34R 和 P36 封存结果逐项复建两张终检表并与开发报告比对。其余表格由 `render_p.py` 读取前一快照、当前登记、[逐项判据](P-literature.psv)和[复核判断](P-decisions.json)生成。运行 `python3 docs/validation-history/render_p.py` 后检查相关 Markdown 和 CSV 无差异。原 `render.py` 只适用于历史阶段。

### P 阶段的核对基准

本轮 56 份登记，39 份条件对照、1 份精度规划、10 份材料核验、5 份失败和 P01 一份不完整。合计 411 份登记。当前复原路径下 P 阶段 36,314 条输入、M/N 阶段 19,976 条输入按历史散列核对。按引用次数累计，不能换算成独立样本量。P03、P18 合计 744 组 R50 输出和 P05、P24 合计 744 组 RT 输出通过压缩包完整性核验。P32 单列 291 个旧路径。

独立核验时，在另一 Git 对象库获取研究分支，取同一个 SHA 的全新分离检出。先用 `git fsck --full` 检查对象，再按上面的命令重建登记、核对索引和输入。外部材料是当前云环境同一份已核验源文件，不是重新从不同渠道获取的第二份样本。工作树重建后应无差异。用 `git ls-remote origin refs/heads/studies/detr-recovery refs/pull/10/head` 核对两条引用。P 阶段及历史归档中的普通 Git 分块通过逐文件散列检查。

## M 与 N 的恢复边界

从研究分支快照 `e62e3465c95b7ca6567ee589cbbf4a22f6340100` 读入 274 次登记。L 阶段及以下旧说明按当时快照保留。以[续核](../DETR-followup.md)、[登记索引](../DETR-run-index.md)和[逐次批注](../DETR-validation-runs.md)为当前入口。

- M01–40 共49次登记，40次正常退出。M12 和 M12R 均失败，M12S 成功。M20 名单校验失败，M20R 恢复原坐标偏移。M32–37 六次因局部变量遮蔽模块而失败，M32R–37R 各自关联首试。原产物和 stderr 全部保留，失败不提供有效端点。每次的上级、方案、启动、源树和文件散列以登记本身为准。
- M 的源码由原工作树分批送入分支，`start.json` 的本地提交不保证是远端可达对象。例如 M01 的 936ef0e991f376d9232e3886ae3bbe3ba84188e8 在 GitHub 的 commit API 返回 404。能确认各入口文件在 e62e346 中可读，未能证明每个旧执行树与该快照完全相同。未重跑旧 M，也未补造旧 Git 对象。N 的源提交和树可从分支历史直接核验。
- N01–18 按离线流程先本地提交与登记、分批推送，N03、N04 初版误把多指标合取区间，保留正常退出状态和 invalid 批注。只纳入逐列计算并关联首试的 N03R、N04R。N19 起按在线流程登记。早期部分新分析未设 parent，依据 plan 内 sources、inputs 和原清单追踪，不改历史。
- N11–13 的原图来自 images.json 中 D32 的 coco_url（HTTPS），使用 [R50 权重](https://dl.fbaipublicfiles.com/detr/detr-r50-e632da11.pth)。早期计划通过 weights 和 SHA 登记，未单列 external_weights 标志。N19–20 另用原 [subset.json](../../experiments/runs/20261228T201819Z-c535523b0ec1/outputs/subset.json) 中 0–127 及 512–639 图像，教师使用 [DC5 权重](https://dl.fbaipublicfiles.com/detr/detr-r50-dc5-f0fb7ef5.pth)。原图片与外部权重不随库分发。重建缓存按运行 ID 留存，*.npz.b64 是原始 NPZ 的 zlib 压缩后再 base64 编码。N19 单线程坐标最大误差0.425像素，失败。N19R 恢复原双线程，分数、类别、坐标全等。DC5 校验尺寸与名单，并以双处基准检查端点。
- M09 的 [CSV](https://github.com/katyazavr/sam2-interactive-segmentation/blob/57a97f9da9c4473729c96e138043ec625f792051/data/processed/objects.csv) 在 ../round2/objects.csv，SHA-256 cdb3657762417b743217b4f3d1cc50d69a536f07d21317354df2a74b9129d098，Git blob 58031abdcfe3a4ac22e6385c59aed74e006e3f3d，复取双重校验一致。N27–28 的[官方压缩包](https://images.cocodataset.org/annotations/annotations_trainval2017.zip) 在 ../data/annotations_trainval2017.zip，SHA-256 113a836d90195ee1f884e704da6304dfaaecff1f023f49b6ca93c4aaae470268。原 ann2.json 的 SHA-256 与包中 instances_val2017.json 一致。完整文件用于指纹校验与开发图 ID 白名单提取。不对其他图做统计、推理或选取。
- 环境包以每条 start.json 为准。N 前向使用 CPU PyTorch 2.7.1、torchvision 0.22.1，原计划中 180 秒是单个方案预算。多臂配对脚本在同一登记内共享输入，逐臂事件与输出可分开核查。重抽和等范数参照仅用于诊断。APnc、COCO AP、同类最大匹配命中及按分数贪心匹配口径不同。

在仓库根目录执行。首个缓存命令只读归档，传入 `--write` 才解码至 ../data/运行ID 并核对散列，已有文件不会覆盖。外部输入缺失在输入检查里单报，不能用缺失计数代替验证成功。复现实验使用原计划复制件、原启动 argv 和新的登记，cache 生成器会写入新的 ID。恢复时直接读已归档文件即可。

```bash
python3 ledger.py verify
python3 ledger.py index
python3 ledger.py query "SELECT status, count(*) FROM runs GROUP BY status"
python3 docs/validation-history/check_caches.py
python3 docs/validation-history/check_inputs.py
python3 docs/validation-history/check_report.py
```

### 中断续接

远端 b6a4019 的 N35 只有登记文件。本地确有 inputs.jsonl、八组原始事件、summary.json 与空 order.jsonl，缺少输入后清单、结束事件和退出码。用 ledger.py recover 按 incomplete 原样封存，未重跑。关联 N36 只核验 36 项输入的当前散列和 1024 项已保存 AP 的成对差，所有极值与计数同摘要一致，不推定原进程成功。N26both 在远端确认时出现 HTTP 503，子进程没有启动。N31 图号索引错误、N32 超时，均另立关联重试。

## 历史说明（截至 L43）

[验证清单](../DETR-validation.md) · [运行和判据](../DETR-validation-runs.md) · [原记录规范](../../experiments/README.md)

本轮从 `studies/detr-recovery` 的 `ac2f2b8` 接续。先取回初始 180 条登记的 2722 个文件及本轮所需源码，核对指纹，再运行记录器的完整性检查。网络环境不支持直接从本地 Git 推送，使用项目的离线登记方式。执行树是由上述文件构成的局部快照，独立于 GitHub 完整仓库。批量传输只改变发布方式。每次执行前的代码提交、独立登记、封存、批注和失败重试均可由本目录复原。

## 发布对应表

|阶段|离线提交截至|GitHub 完整仓库提交|
|---|---|---|
|研究快照与 180 条登记|`a8167a7`|[ac2f2b8](https://github.com/victorzhong0110/DETR/commit/ac2f2b8a6828451e684fc031dad532eb454a352f)|
|L01–27 代码与计划|`0210faa`|[fad5849](https://github.com/victorzhong0110/DETR/commit/fad58493123c596faf43c5fbd80a8202aaa7a6e6)|
|L01–27 登记和封存|`b6a6dec`|[57ea6b6](https://github.com/victorzhong0110/DETR/commit/57ea6b6ec98c29e9c4109d644930b0a27c6825f0)|
|L01–27 批注|`6aad0dc`|[aaee386](https://github.com/victorzhong0110/DETR/commit/aaee3866d8fc568a5684a0bb3dbb2dc0ddeb9afd)|
|L28–36 代码与计划|`4273e7f`|[a9583bb](https://github.com/victorzhong0110/DETR/commit/a9583bbbe479dfe6cccb34b6d20810ac81664f3f)|
|L28–36 登记和封存|`d42df88`|[e68262e](https://github.com/victorzhong0110/DETR/commit/e68262ee60663f2e0e68cb21892823d531562a6d)|
|L28–36 批注与 L37–38 全部尝试|`eb0ae30`|[4240f8b](https://github.com/victorzhong0110/DETR/commit/4240f8b98c8e73328c6d1a79e14a4ea830d56a97)|
|L39 匹配序列复查|`c6d90f2`|[da78d05](https://github.com/victorzhong0110/DETR/commit/da78d05aa7f1e6f6906391581e7eb53480115c61)|
|L40–43 含阈值重试|`30697a4`|[0bcc612](https://github.com/victorzhong0110/DETR/commit/0bcc612631b3e579e8f19bb0efdbf1802db3be29)|

在 `0bcc612` 上，新增的 528 个文件已逐一从 GitHub 读回核对 blob。基于完整起始树加上 [528 个对象](new-blobs.txt)独立构造的根树与该提交的根树相同，均为 `0111619c671a4f940fbd5feb05761cad4a02d275`。未替换原 180 条登记的任何文件。随后仅补交清单、索引追加行与恢复材料。

|时点|完成|失败|不完整|总数|
|---|---:|---:|---:|---:|
|[接手](initial-status.log)|175|4|1|180|
|新增|43|2|0|45|
|[本轮封存](final-status.log)|218|6|1|225|

- [初验](initial-verify.log) · [恢复工作后复验](rejoin.log) · [封存后校验](final-verify.log) · [首次恢复演练](rehearsal-01.log)。时间以各登记的 UTC 字段为准。
- [控制台](console/)保存启动脚本输出。`first` 是 L01–27，`further` 是 L28–31，`heads` 是 L32–36，`tie` 和 `retry` 是 L37 首试及重试，`pair`、`trace` 是 L38、L39。其余按编号命名。逐步事件与原始标准流以各登记目录为准。
- [提交清单](commits.txt)由新至旧，列出全部 145 个本地提交、树、父提交和标题。补充包 `objects.pack.b64` 保存恢复所需的提交、树和未在当前版本直接保留的旧文件对象。它依赖完整检出中的 Git 数据，单独下载这个包不能复原。
- 核验范围是 180 条旧登记的存档完整性和 45 条新增登记的原始执行历史。更早的源码恢复见[前一阶段](../DETR-recovery.md)。没有为旧的 incomplete 记录推断停止位置，也没有补造未取得的外部图像或标注。

## 复核

在包含本轮交付的工作树根目录运行。脚本不更新当前分支或实验库。恢复脚本向临时裸库导入当前提交的 blob 和补充对象，校验全历史、前后两棵实验目录树、每个新增文件、每项执行的源码树及登记顺序。退出时只移除临时裸库。

```bash
python3 ledger.py verify --base ac2f2b8a6828451e684fc031dad532eb454a352f
python3 ledger.py index
bash docs/validation-history/verify.sh
python3 docs/validation-history/render.py --check
```

按交付版本复核清单。若后续版本已继续追加，先在独立工作树检出该次文档提交。[decisions.psv](decisions.psv) 的六列依次为问题编号、A 判定、B 判定、协议号、证据边界、下一项最小检验或停点。支、弱、未分别表示支持、削弱和仍无法区分。判定是根据事先写下的判据及原观察作的人工解读。生成器读取原始竞争解释、这些判定、两段正文和各登记元数据，校验全部 ID 与异常重试关系，不训练或重算科学指标。为避免误写，生成模式只创建尚不存在的报告，登记索引只许追加。

若需再做实测，取对应 `start.json` 的命令、环境和 `plan.json` 的输入清单另立计划，再以原编号为父项通过记录器启动，禁止复用原执行目录。保存的二进制数组在相应脚本中按原格式读取。CPU 重放与冻结头更新均依赖既有归档，不等同于从图像训练全新模型。
