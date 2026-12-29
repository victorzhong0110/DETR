# 低成本验证的证据与恢复方法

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
