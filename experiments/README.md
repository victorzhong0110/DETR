# DETR 实验数据库

每次运行都有独立目录，入口是 [runs](runs/)。原始证据以 Git 文件和 Git LFS 对象为准，SQLite 是能随时重建的查询索引。每次执行会自动提交登记和封存两次。重试、纠错和解释都新增记录。

## 先查记录

在仓库根目录运行，使用 Python 3.10 或更新版本，支持 macOS 与 Linux。记录器只依赖标准库、Git 和项目使用的 Git LFS。

```bash
python3 ledger.py query
python3 ledger.py query "SELECT id, status, rc, outcome FROM runs WHERE status!='completed' OR outcome IN ('worse','no_gain','invalid','inconclusive')"
python3 ledger.py query "SELECT id,epoch,step,json_extract(payload,'$.loss') AS loss FROM events WHERE phase='loss' ORDER BY id,epoch,step"
python3 ledger.py verify
python3 ledger.py index
```

`query` 从当前文件即时读取，包含尚未封存的运行。正式分析前先验真。重建的数据库写到当前 Git 工作树的元数据目录，命令会打印实际路径。不同机器无需合并二进制数据库。

| 表 | 能查到什么 |
|---|---|
| runs | 运行起止、父编号、假设、对照、数据、改动、种子、判据、原命令、提交、状态和最新结论 |
| events | 各进程每一步的原始事件。按 rank、epoch、step 联结，payload 是完整 JSON |
| files | 封存时各证据文件的路径、字节数与 SHA-256 |
| notes | 所有追加的分析、判断与订正，含时间 |

## 做一次实验

1. 使用独立工作树，检查 `git status`、`git remote -v` 与当前分支。确保 origin 是授权的私有项目，仓库中没有无关的待推送提交。第一次在训练机上执行 `git lfs install --local` 与 `git lfs pull`。检查本机空间、网络和远端 LFS 额度，按每轮模型与优化器状态的实际大小计算需求。
2. 在 [plans](plans/) 复制一份计划，使用新名称，和源代码一起提交。额外保留动机、配置、数据来源、类别映射、匹配方法、最小有意义的差值、资源预算与替代解释。输入路径从仓库根目录解析，外部数据可使用绝对路径。将命令实际读取的所有数据目录、配置文件、预训练与恢复权重放入 inputs，目录逐文件计算哈希。数据集必须保留可复取版本和实际划分，外部数据自身由持有者按许可保存。软链接不会被静默跟随。
3. 每次执行使用一个新 ID。下例一是可以运行的工程验收。下例二是完成独立计划和数据准备后的训练用法。参数需要对应本机和计划。记录器自动分配输出目录，禁止再传 `--output_dir`。

```bash
python3 ledger.py run --sync --plan experiments/plans/recorder.json -- python3 -m unittest discover -s tests -v
python3 ledger.py run --sync --plan experiments/plans/r50.json -- python3 main.py --coco_path /data/coco --seed 42 --device cuda --epochs 1
```

指定 `--sync` 时，启动前先登记并确认远端，结束后无论退出码是否为零都尝试同步，推送的目标为 origin 的同名分支。离线时去掉该选项，先写本地 Git。在所有证据到达远端前保留原机器与工作树。续训要使用 `--parent 原编号` 和实际的 `--resume 本地权重路径`。外来预训练权重在计划中声明来源、`external_weights: true` 与对应 inputs。禁止把同一轮重跑覆盖到原目录。

4. 复核后用下列命令追加说明。结论可取 improved、no_gain、worse、inconclusive、invalid、engineering。没有复核时为 unreviewed。工程检查、假设被证伪和程序崩溃是不同事实。记录实际分子分母、估计值及其波动。没有实测值时不得填零代替。

```bash
python3 ledger.py note "$RUN_ID" "$OUTCOME" "$OBSERVATIONS"
python3 ledger.py verify
python3 ledger.py index
python3 ledger.py sync
```

## 每次保留的内容

| 路径 | 原始证据 |
|---|---|
| plan.json | 启动时计划原件，按字节复制 |
| start.json | UTC 时间、原始参数数组、工作目录、软件包、设备探测、选定环境变量、Git 提交与树 |
| inputs.jsonl、inputs.after.jsonl | 运行前后逐文件内容指纹、字节数、路径和角色。输入或代码变动会标为 invalid |
| streams/ | 分离的 stdout、stderr 原始字节。order.jsonl 逐次记录相对纳秒、流、偏移和长度，反映读取顺序，不能倒推两个进程实际发出消息的先后 |
| outputs/ | 运行专属产物目录。标准入口在这里写事件、初始状态、每轮模型、优化器、调度器、评估原件与原始日志 |
| end.json | 原始退出码、终止信号、持续时间、运行状态、完整文件目录和逐文件校验值。登记前失败或断电时部分字段可能没有观测值 |
| recorder-error.txt、notes/ | 记录器异常原文与后续独立追加的说明。补充说明不能改变原始退出状态 |

```bash
cat "experiments/runs/$RUN_ID"/streams/stdout-*.bin > /tmp/detr-stdout.raw
cat "experiments/runs/$RUN_ID"/streams/stderr-*.bin > /tmp/detr-stderr.raw
```

某个流没有任何字节时不生成对应文件。原始日志允许包含回车、非 UTF-8 字节和二进制。标准 DETR 入口还记录配置、实际种子、变换后的框与标签、样本次序、各项损失、学习率、裁剪前梯度范数、更新完成标志、验证预测与轮次统计。梯度裁剪关闭时该范数为空。非有限数保留为字符串，原始终端输出不变。逐步取值和存储会影响速度，计时对照应采用一致的记录强度。

自定义脚本取 `Path(os.environ["DETR_RUN"]) / "outputs"` 作为产物目录，通过 `experiment_log.emit("阶段名", step=i, ...)` 写逐步事件。所有进程必须在主命令返回前结束。分布式任务须共享目录并分配不同的 rank。额外的输入、人工操作、临时脚本、可视化和数据转换同样记录，报告中引用具体 ID。录制的边界是已声明输入、实际输出与被仪器记录的事件。无法从外部恢复未输出的内存状态、缓冲区丢失的内容或任意未登记的旁路任务。

## 失败与恢复

- failed 表示非零退出。interrupted 表示信号或中断。input_error、launch_error、registration_error 和 recorder_error 分别区分输入检查、命令启动、远端登记和记录过程的故障。completed 只表示正常执行完毕。登记后尚无结束记录会显示 unsealed。
- 若记录器被强杀，先确认所有本机和远端工作进程已经停止。先备份未提交目录，再运行 `python3 ledger.py recover "$RUN_ID" "实际发生的情况与缺失部分"`。恢复会保留已写出的字节、将状态设为 incomplete，真实退出码未知，恢复时刻另作标注。禁止改成 completed。
- 若提交或网络中断，保留工作树和所有 LFS 对象。若 end.json 已存在，先核查封存清单与错误，恢复缺失的存储或连接并完成该次提交，不得删除 end.json 再跑。同步失败时排查远端分歧，不强推。新克隆执行 `git lfs pull`、`python3 ledger.py verify` 和 `python3 ledger.py index`。
- 版本校验会拒绝已知 Git 历史中对原始库的修改与删除。审查变更时额外执行 `python3 ledger.py verify --base <已核实的旧提交>`。哈希能发现内容漂移，不能证明仓库外没有人另跑过实验。原始输入不含私钥、访问令牌、凭据或未授权材料。不要把机密写入命令行或日志。
- 所有检查点均保留，训练成本包含存储和同步成本。授权、空间或 LFS 额度不足时，应保留并说明阻塞情况，在新尝试开始前调整可承担的实验规模。禁止悄悄降为只存哈希或只存最佳权重。

## 当前研究问题

[融合假设草案](plans/fusion-hypothesis.json) 仍处于 proposal-only，不能直接运行。先在相同数据、训练与调参预算下比较原版和固定融合，再判断动态权重能否超过固定融合与共享标量。分开记录收敛速度、发散、显存、延迟和最终指标。无提升、不可优化、预算不够、证据不足各有不同含义。此前的文献、学习示例和假设不计作已经完成的训练。
