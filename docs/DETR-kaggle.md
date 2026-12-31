# Kaggle 条件实验预案

2026-12-31。本次环境未发现 Kaggle 连接、客户端、已配置的 API 环境项或标准凭证文件。没有使用其他服务凭证，没有登录、上传、调用 LLM 或启动 GPU 任务。实际可用额度和 GPU 型号未知。下列是条件估计。已准备[配对脚本](../kaggle_window.py)和[提案](../experiments/plans/kaggle-window.json)，仅作语法与字段检查，未在 CUDA 上执行。

## 何时值得用额度

1. 先检查 [P31 的精度证据](DETR-next.md)。只在同一规则通过等像素整图、密度和轮换对照，或另有明确的部署延迟决策时才有理由执行 K01。在同一批图上把 CPU 结果重新测成 GPU 精度没有独立验证价值。
2. 用已获授权的账号在其可信环境检查 [Kaggle 配额](https://github.com/Kaggle/kaggle-cli/blob/main/skills/references/quota.md)，可用支持该命令的 CLI 执行 `kaggle quota --format json`。核实实际剩余时间、刷新点、可用机型和免费状态。只记配额与时间，不把身份信息或命令原始凭据写入实验。额度不足以覆盖准备和 30 分钟上限时不开机。
3. 依[官方元数据说明](https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels_metadata.md)使用私有 Notebook，`is_private=true`，`enable_internet=false`。先在 CPU 会话检查材料与环境，GPU 会话限定一张卡，不能自动购买。只用许可允许在该环境处理的输入。不得把研究分支、原图或权重作为公开数据集发布。

## K01 可复现的配对消融

- 在私有工作副本从研究分支已核对的提交建立独立实验分支，记录父提交和树。将 Git 历史与已封存运行以私有只读输入带入，再复制到可写工作目录。使用有提交权限的本地 Git 工作副本。原目录不写入。保持 Git 对象和工作树完整，先做 `python3 ledger.py verify`。
- Python 3.12，PyTorch 2.7.1、torchvision 0.22.1 对应的兼容 CUDA 构建，pycocotools 2.0.11。P31 的 start.json 留有其余包版本。不同环境须单独登记。将 R50 原权重放在仓库同级的 `data/model.pth`，原图只放 `data/kg-window` 下的 32 张，文件名按 P17 的 extra.json 前 32 行。程序校验开发序 [512,544)、图片和权重散列。不得挂入 V4000。
- 冻结模板已指定起点、顺序、样本数、阈值、上限和条件。下列命令仅在前置条件满足后供离线执行。每次新任务需另开方案及编号，不能重用一个未结束的目录。线上环境可用时按项目规范先同步登记。Kaggle 离线场景按既有规则在本地 Git 先登记，取回后再推送。

```bash
python3 ledger.py verify
python3 - <<'PY'
import json
from pathlib import Path
src=Path('experiments/plans/kaggle-window.json')
p=json.loads(src.read_text())
assert p.pop('status')=='proposal-only'
with src.with_name('dev-K01.json').open('x') as f:
    json.dump(p,f,ensure_ascii=False,indent=2)
PY
git add experiments/plans/dev-K01.json
git commit -m 'Freeze K01 single-GPU paired latency protocol'
python3 ledger.py run --parent 20261231T001510Z-003253f27a7f --plan experiments/plans/dev-K01.json -- python3 kaggle_window.py K01
```

计时从已有高档整图张量开始，含二次缩放、数据传输、网络、选择与合并。排除首次解码与共享预处理。每图两轮预热、两顺序各五对，保留每次原预测、耗时、选窗与显存峰值。两顺序均至少 24/32 图更快且跨图时间比中位数低于 0.95，才支持该卡上的速度优势。总计 1,152 次前向，按单次 0.03–0.3 秒加主机开销估计约 3–15 GPU 分钟，最迟 30 分钟停。实际计费时间另含平台启动与数据准备。

取回完整提交与封存数据。按真实运行结果补 `ledger.py note`，再做 `verify`、`index`，核对与研究分支的关系后按正常历史同步，禁止强推。失败或会话中断保留原件，缺退出码按不完整恢复。只保存最终表格无法重建过程。

## 短训的启动条件

若将来取得同架构独立训练起点，且新图上确有浅层定位增益，可用 K02 检查动态融合是否值得扩展。当前 F31A 与 F32B 没有达到这一条件。计划固定 320/533、残差范数 5%、相同投影宽度与初始化，逐臂使用等宽 C5、对齐 C4 固定混合、真实邻域门控、同参数空间错位门控。分别检验浅层增益和门控增益。

每臂重新从同一权重启动，只训练相同投影与末端适配器，冻结其余参数。用原 T128，batch 4，AdamW，学习率 0.0001，权重衰减 0.0001，固定 128 步，梯度裁剪范数 0.1。种子 42、137 各四臂，共 1,024 步。输入顺序同种子配对。以独立来源且未用于调参的至少 128 张含小目标图共同复评。主指标为小目标 AP75，次指标为小目标 AP 和整图 AP，2,000 次图级重抽。对齐减等宽、门控减固定及错位的主差区间须在两种子都全正且另两指标不降，才进入下一阶段。任一主差反向即停该假设，不搜索额外种子。

按单步 0.2–1.5 秒及八次评测估算约 0.3–1 GPU 小时，需按实际卡型重估。该段是条件设计，尚无独立起点和新图，不作为执行记录。执行前须另提交实现和逐臂计划，不能用当前模板启动训练。
