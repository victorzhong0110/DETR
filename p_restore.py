"""Restore only accepted N19R and N20 caches; compare each stored digest."""
import base64,hashlib,json,zlib
from pathlib import Path
from experiment_log import active,emit
out=active()/'outputs'
report={}
for role,path in json.loads((active()/'plan.json').read_bytes())['inputs'].items():
    d=Path(path)
    target=Path('../data')/d.parent.name
    target.mkdir(exist_ok=True)
    n=0
    for f in sorted(d.glob('events-*.jsonl')):
        for e in map(json.loads,f.open()):
            if e['phase'] not in ('features','dc5'):continue
            i=e['step']
            raw=zlib.decompress(base64.b64decode((d/f'{i}.npz.b64').read_bytes(),validate=True))
            h=hashlib.sha256(raw).hexdigest()
            assert h==e.get('sha256',e.get('digest'))
            p=target/f'{i}.npz'
            if not p.exists():p.open('xb').write(raw)
            assert p.read_bytes()==raw
            emit('restore',step=i,role=role,file=str(p),sha=h)
            n+=1
    assert n==(256 if role=='features' else 128)
    report[role]=n
(out/'summary.json').write_text(json.dumps(report))
print(report)
