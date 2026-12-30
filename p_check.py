"""Check the incoming whitelist against manifests before any new predictions."""
import hashlib, json
from pathlib import Path
from collections import Counter, defaultdict
from PIL import Image
from experiment_log import active, emit

P = {k: Path(v) for k,v in json.loads((active()/'plan.json').read_bytes())['inputs'].items()}
out = active()/'outputs'
def read(k): return json.loads(P[k].read_bytes())
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
s = read('split')
assert s == sorted(s, key=lambda i:(hashlib.sha256(f'detr-v1|42|{i}'.encode()).hexdigest(), i))
val = read('ann')
v = val['images']
t = read('subset')['images']
assert [r['id'] for r in v] == s[:512]
assert len({r['id'] for r in t})==640 and not set(s)&{r['id'] for r in t}
assert {a['image_id'] for a in val['annotations']} <= set(s[:512])
assert digest(P['ann'])==digest(P['sealed'])
assert digest(P['weights'])=='e632da11ec76ae67bac2f8579fbed3724e08dead7d200ca13e019b197784eadc'
for r in map(json.loads,P['rt_manifest'].open()):
    if r['role']=='rt': assert digest(P['rt']/Path(r['file']).name)==r['sha256']
old=defaultdict(set)
for k,p in P.items():
    if k.startswith('previous'):
        for r in map(json.loads,p.open()):
            name=Path(r['file']).name
            if name.endswith('.jpg'):old[name].add(r['sha256'])
fetched={Path(r['file']).name:r['sha256'] for r in map(json.loads,P['fetch'].open()) if r['phase']=='fetch'}
seen=set()
report={}
for name,rows,folder in [('D',v[:256],'images'),('E',v[256:],'images'),('T',t[128:160],'train')]:
    summary=Counter()
    for j,r in enumerate(rows):
        fn=r['file_name']
        p=P[folder]/fn
        h=digest(p)
        assert h==fetched[fn] and h not in seen
        seen.add(h)
        with Image.open(p) as im:
            im.load()
            assert im.size==(r['width'],r['height'])
        if old[fn]:assert h in old[fn]
        summary['matched_prior']+=bool(old[fn])
        summary['images']+=1
        emit('identity',group=name,step=j,image=r['id'],file=fn,sha=h,license=r['license'],prior=sorted(old[fn]))
    report[name]=dict(summary)
assert report['D']['matched_prior']==256
assert not report['E']['matched_prior']
(out/'summary.json').write_text(json.dumps(report))
print(report)
