"""Restore specifically enumerated M/N external paths. Only compare file identities."""
from experiment_log import active,emit
from pathlib import Path
import concurrent.futures as cf
import json
import hashlib
import subprocess
import signal
signal.alarm(850)
cfg=json.load(open(active()/'plan.json'))
paths={k:Path(v) for k,v in cfg['inputs'].items()}
special=cfg['sources']
def read(f):return json.loads(f.read_bytes())
train=read(paths['subset'])['images']
allow={r['file_name'] for r in train[:128]+train[512:640]}
val={f'{i:012d}.jpg' for i in read(paths['split'])[:256]}
assert len(allow)==256 and len(val)==256 and not allow&val
spec={}
for name in ('export','images','dc'):
    for x in map(json.loads,paths[name].open()):
        f=Path(x['file'])
        if f.parent==Path('../data/images'):
            assert f.name in val
            sources=[str(paths['val']/f.name)]
        elif f.parent==Path('../data/pics/train'):
            assert f.name in allow
            sources=[url+f.name for url in special['train']]
        elif str(f)=='../data/subset.json':
            sources=[str(paths['subset'])]
        elif str(f) in special:
            sources=special[str(f)]
        else:continue
        spec[f]=(x['bytes'],x['sha256'],sources)
assert len(spec)==291
assert {f.name for f in spec if f.parent==Path('../data/pics/train')}==allow
def restore(f):
    n,sha,urls=spec[f]
    f.parent.mkdir(parents=True,exist_ok=True)
    history=[]
    for src in ([str(f)] if f.exists() else urls):
        if src.startswith('https://'):
            result=subprocess.run(['curl','-fsSL','--max-time','120' if n>1000000 else '25',src],capture_output=True)
            raw=result.stdout
            rc=result.returncode
            err=result.stderr.decode(errors='replace')
        else:
            raw=Path(src).read_bytes()
            rc=0
            err=''
        digest=hashlib.sha256(raw).hexdigest()
        history.append(dict(source=src,rc=rc,stderr=err,n=len(raw),sha=digest))
        if rc or digest!=sha or len(raw)!=n:continue
        if f.name=='objects.csv':
            blob=hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()
            history[-1]['git_blob']=blob
            assert blob=='58031abdcfe3a4ac22e6385c59aed74e006e3f3d'
        if not f.exists():f.open('xb').write(raw)
        assert hashlib.sha256(f.read_bytes()).hexdigest()==sha
        return True,history
    return False,history
missing=[]
with cf.ThreadPoolExecutor(8) as pool:
    futures={pool.submit(restore,f):f for f in spec}
    for fut in cf.as_completed(futures):
        f=futures[fut]
        ok,h=fut.result()
        emit('restore',file=str(f),expected=spec[f][1],n=spec[f][0],history=h,match=ok)
        if not ok:missing.append(str(f))
summary=dict(required=len(spec),verified=len(spec)-len(missing),missing=sorted(missing))
(active()/'outputs'/'summary.json').open('x').write(json.dumps(summary))
print(summary)
