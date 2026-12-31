"""Materialize only the fixed development whitelist, retain every fetch attempt."""
from experiment_log import active,emit
from pathlib import Path
import concurrent.futures as cf, hashlib,io,json,subprocess,zipfile,signal
from PIL import Image

signal.alarm(600)
out=active()/'outputs'
P={k:Path(v) for k,v in json.load(open(active()/'plan.json'))['inputs'].items()}
base=Path('../data')
def write(f,z):
    f.open('x').write(json.dumps(z,ensure_ascii=False)+'\n')
def fetch(job):
    path,urls,wh,sha=job
    log=[]
    for url in urls:
        if path.exists():break
        r=subprocess.run(['curl','--max-time','70' if sha else '15','-fsSL',url],capture_output=True)
        b=r.stdout
        log.append([url,r.returncode,r.stderr.decode(errors='replace'),len(b),hashlib.sha256(b).hexdigest()])
        if r.returncode:continue
        if sha and log[-1][-1]!=sha:continue
        if wh:
            try:
                im=Image.open(io.BytesIO(b));im.load()
                assert im.size==wh
            except Exception as e:
                log[-1].append(repr(e))
                continue
        path.open('xb').write(b)
    return dict(file=str(path),attempts=log,sha256=hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None)

ids=json.load(open(P['split']))[:512]
assert len(set(ids))==512
with zipfile.ZipFile(P['archive']) as f:
    raw=f.read('annotations/instances_val2017.json')
assert hashlib.sha256(raw).hexdigest()=='e8c7f7908f1d7278341fae127d0da654f102f11bd7b21d8aeefa635b8c810b6f'
gt=json.loads(raw)
keep=set(ids)
images={r['id']:r for r in gt['images'] if r['id'] in keep}
gt['images']=[images[i] for i in ids]
gt['annotations']=[a for a in gt['annotations'] if a['image_id'] in keep]
write(base/'pann.json',gt)
write(out/'pann.json',gt)
jobs=[]
for name in ['pval','ptrain','prt']:(base/name).mkdir()
for folder,group,rows in [('pval','val2017',gt['images']),('ptrain','train2017',json.load(open(P['subset']))['images'][128:160])]:
    for r in rows:
        fn=r['file_name']
        if 'old' in P and folder=='pval' and (P['old']/fn).exists():
            (base/folder/fn).open('xb').write((P['old']/fn).read_bytes())
        urls=[u+group+'/'+fn for u in ['https://images.cocodataset.org/','https://s3.amazonaws.com/images.cocodataset.org/','https://huggingface.co/datasets/merve/coco/resolve/main/']]
        jobs.append((base/folder/fn,urls,(r['width'],r['height']),None))
for r in map(json.loads,open(P['rt_manifest'])):
    if r['role']=='rt':
        name=Path(r['file']).name
        jobs.insert(0,(base/'prt'/name,['https://huggingface.co/PekingU/rtdetr_r50vd/resolve/main/'+name+s for s in ['','?download=true']],None,r['sha256']))
results=[]
with cf.ThreadPoolExecutor(8) as pool:
    for f in cf.as_completed([pool.submit(fetch,j) for j in jobs]):
        rec=f.result();emit('fetch',**rec);results.append(rec)
miss=[r['file'] for r in results if not r['sha256']]
summary=dict(total=len(jobs),missing=miss)
print(summary)
write(out/'summary.json',summary)
