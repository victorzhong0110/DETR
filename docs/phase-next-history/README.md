# 第三至第五阶段本地记录与 GitHub 归档的对应

本地工作树来自先前保存的代码快照，GitHub 同名项目有另一条提交历史。此次通过 GitHub 对象接口同步逐文件内容。原始运行目录中的本地提交号保持不变。每个编号的登记、封存、解释和父提交都列在 [commits.txt](commits.txt)。[tip.txt](tip.txt) 对应添加本说明前的本地研究分支。

所有当前版本的文件已直接纳入仓库，日常核对只需 ledger.py。若需查找 start.json 中本地 source_commit 的精确代码版本，以下命令在新建的临时裸库中恢复原始本地历史，不修改当前分支。附带的包补齐提交、树和被替换过的文件内容，现有原始文件的 Git 对象直接取自当前分支。请在本次归档的完整检出中执行。

```bash
set -eo pipefail
dir=$(mktemp -d)
git init --bare "$dir"
git ls-tree -r HEAD | awk '{print $3}' | sort -u | git pack-objects --stdout | git -C "$dir" index-pack --stdin
python3 -m base64 -d docs/phase-next-history/objects.pack.b64 | git -C "$dir" index-pack --stdin
git -C "$dir" update-ref refs/heads/ledger "$(cat docs/phase-next-history/tip.txt)"
git -C "$dir" fsck --strict --no-dangling
git -C "$dir" log --format='%H %T %P %s' ledger | cmp - docs/phase-next-history/commits.txt
git -C "$dir" log -5 --oneline ledger
```

裸库默认 HEAD 尚未指向 ledger 的提示不影响检查。外部图像、标注、预训练权重不属于 Git 对象，按运行清单和授权单独取得。
