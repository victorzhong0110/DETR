#!/usr/bin/env bash
# Run from a full checkout of this publication. No changes to its refs or objects.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
h=docs/validation-history
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
review="$tmp/review.git"
git init -q --bare "$review"
git ls-tree -r HEAD | awk '$2=="blob"{print $3}' | LC_ALL=C sort -u |
  git pack-objects --stdout | git -C "$review" index-pack --stdin
python3 -m base64 -d "$h/objects.pack.b64" | git -C "$review" index-pack --stdin
git -C "$review" update-ref refs/heads/validation "$(cat "$h/tip.txt")"
git -C "$review" symbolic-ref HEAD refs/heads/validation
git -C "$review" fsck --strict --no-dangling
git -C "$review" log --format='%H %T %P %s' | cmp - "$h/commits.txt"
python3 - "$review" "$h" <<'PY'
import json, subprocess, sys
from pathlib import Path

repo, h = sys.argv[1], Path(sys.argv[2])
def call(*args):
    return subprocess.check_output(['git', *args], text=True).strip()
def git(*args):
    return call('-C', repo, *args)
def check(truth, reason):
    if not truth:
        raise ValueError(reason)
def inventory(s):
    return {line.split('\t')[1]:line.split()[2] for line in s.splitlines()}
root = git('rev-list','--max-parents=0','HEAD')
for rev,name in ((root,'old'),('HEAD','final')):
    check(git('rev-parse',rev+':experiments/runs') == (h/(name+'-tree.txt')).read_text().strip(), name)
tip = inventory(git('ls-tree','-r','HEAD'))
published = inventory(call('ls-tree','-r','HEAD'))
manifest = {line.split('  ',1)[1]:line[:40] for line in (h/'new-blobs.txt').read_text().splitlines()}
check(len(manifest)==528 and set(git('diff','--name-only',root,'HEAD').splitlines())==set(manifest),'file set')
for path, sha in manifest.items():
    check(tip[path]==published[path]==sha,path)
runs = sorted({p.split('/')[2] for p in manifest if p.startswith('experiments/runs/')})
messages = git('log','--reverse','--format=%H %s').splitlines()
check(len(messages)==145 and len(runs)==45, 'counts')
for rid in runs:
    path='experiments/runs/'+rid+'/'
    start=json.loads(git('show','HEAD:'+path+'start.json'))
    source=start['source_commit']
    check(git('rev-parse',source+'^{tree}')==start['source_tree'],rid+' source tree')
    positions=[]
    for action in ('Register','Seal','Annotate'):
        found=[n for n,line in enumerate(messages) if line[41:].startswith(action+' '+rid+' ')]
        check(len(found)==1,rid+' '+action)
        positions.extend(found)
    a,b,c=positions
    check(0<a<b<c and messages[a-1][:40]==source,rid+' source order')
    for step, filename in ((a, 'start.json'),(a,'plan.json'),(b,'end.json'),(c,'notes')):
        key=path+filename
        check(git('rev-parse',messages[step][:40]+':'+key)==git('rev-parse','HEAD:'+key), key)
print('OK: 145 commits, before/after runs trees, 528 published blobs, 45 source trees and register/seal/annotate sequences.')
PY
