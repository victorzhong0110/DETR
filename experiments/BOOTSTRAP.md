# 首次入库核对

原始代码来自项目提供的 DETR.rar 中的 Git 快照 29901c51d7fe8712168b8d0d64351170bc0f83e0。首次入库的 [43 个原版文件](https://github.com/victorzhong0110/DETR/tree/4a36a52f87db2bcaa4b291dbcd57a39de07973b3) 与该提交具有相同的树对象 01eb12b735ff1a26c29eee14434ed5dfe66d943a，保留原许可。上游结果与本项目实验分别记录。

| 初次登记 | 证据 | 状态 | 判断边界 |
|---|---|---|---|
| [20261228T021643Z-7ccf07eba60e](runs/20261228T021643Z-7ccf07eba60e/) | 记录器首次验收，6 项通过 | completed | 子测试含故障注入 |
| [20261228T021832Z-9939a9ad4811](runs/20261228T021832Z-9939a9ad4811/) | 扩展验收，9 项通过 | completed | 含本地裸远端与 Git LFS 新克隆验证 |
| [20261228T021852Z-8b7530e003da](runs/20261228T021852Z-8b7530e003da/) | [DETR 入口检查原始错误](runs/20261228T021852Z-8b7530e003da/streams/stderr-000000.bin) | failed，退出码 1 | 当前隔离环境缺少 torch，未开始训练 |

以上均为工程或环境验证。首次运行使用 Python 的 -S 模式，未加载第三方包。测试中用临时仓库模拟故障，测试断言和总进程原始输出已保留。临时夹具不作研究数据。此表只列初次入库记录，完整动态目录使用 `python3 ledger.py query`。

首次工作区没有可用的 Git 远端直连。通过 GitHub 接口逐次写入相同的文件树，远端的提交者、时间和父提交与本地不同。登记原件保留原本的 source_commit 和 source_tree。可用 [首次提交映射](bootstrap.json) 从本地 SHA 查到对应 GitHub SHA。每个 local_commit 字符串都是对应提交的 Git 原始对象正文。以下命令在完整克隆中验证本地提交标识和两端文件树，不修改仓库。

```bash
python3 - <<'PY'
import json
import subprocess

def git(*args, data=None):
    return subprocess.check_output(["git", *args], input=data).decode().strip()

for local, entry in json.load(open("experiments/bootstrap.json")).items():
    data = entry["local_commit"].encode()
    assert git("hash-object", "-t", "commit", "--stdin", data=data) == local
    assert data.startswith(("tree " + entry["tree"] + "\n").encode())
    assert git("rev-parse", entry["github"] + "^{tree}") == entry["tree"]
    print(local, entry["github"], "OK")
PY
```

对后续在普通克隆中执行的 run --sync，Git 会直接传送本地提交对象。此映射只用于最初这批导入。
