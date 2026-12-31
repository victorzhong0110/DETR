# 恢复记录器的本地提交

当前 GitHub 分支继承 717f0fe。此前两段历史见相邻的 phase-history 与 phase-next-history 目录。此包保留旧会话恢复子树和本轮实际运行的提交、分支合流、登记、封存、批注、旧版文件。提交清单的顶部为新增归档前的本地提交。GitHub 分批传输时沿用原件及本地 source_commit。以下在完整分支根目录运行，不更改当前 Git 历史。

```bash
set -eo pipefail
dir=$(mktemp -d)
git init -q --bare "$dir"
git ls-tree -r HEAD | awk '{print $3}' | sort -u | git pack-objects --stdout | git -C "$dir" index-pack --stdin
for h in phase-history phase-next-history recovery-history; do
  pack=objects.pack.b64
  if [ "$h" = recovery-history ]; then pack=objects-v2.pack.b64; fi
  python3 -m base64 -d docs/$h/$pack | git -C "$dir" index-pack --stdin
  git -C "$dir" update-ref refs/heads/$h "$(cat docs/$h/tip.txt)"
  git -C "$dir" log --format='%H %T %P %s' "$h" | cmp - docs/$h/commits.txt
done
git -C "$dir" fsck --strict --no-dangling
python3 docs/recovery-history/verify_sources.py "$dir"
python3 ledger.py verify
python3 ledger.py index
```

复现旧命令时保留登记路径结构或将相邻工作树中的同哈希文件映射到新计划。allocation_run.py 使用的 ../repo 是 717f0fe 树，后续验证时追加的记录不改变两个被引用的原事件文件。代码可恢复与外部训练数据可访问是两项不同条件。

首次在独立裸库验收时发现第一版包少了续接报告的中间版本 09ca4d5。保留初版和报错，使用 v2 补齐。本次缺口只涉及报告历史。
