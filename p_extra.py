"""Complete the remaining permitted development IDs, without selecting images by outcomes."""
from experiment_log import active,emit
from pathlib import Path
from PIL import Image
import hashlib,json,concurrent.futures as cf,zipfile,io,subprocess,signal
signal.alarm(900)
out=active()/'outputs'
p={k:Path(v) for k,v in json.load(open(active()/'plan.json'))['inputs'].items()}
s=json.load(open(p['split']))
assert len(s)==len(set(s))==5000
ids=s[512:1000]
with zipfile.ZipFile(p['archive']) as z:raw=z.read('annotations/instances_val2017.json')
assert hashlib.sha256(raw).hexdigest()=='e8c7f7908f1d7278341fae127d0da654f102f11bd7b21d8aeefa635b8c810b6f'
db=json.loads(raw)
keep=set(ids)
index={r['id']:r for r in db['images'] if r['id'] in keep}
db['images']=[index[i] for i in ids]
db['annotations']=[r for r in db['annotations'] if r['image_id'] in keep]
old={e['sha'] for e in map(json.loads,p['old'].open()) if e['phase']=='identity'}
assert len(old)==544 and len(keep)==488
(out/'extra.json').open('x').write(json.dumps(db))
dest=Path('../data')/active().name
dest.mkdir()
def fetch(i):
    r=index[i]
    path=dest/r['file_name']
    hist=[]
    for source in ['https://images.cocodataset.org/','https://s3.amazonaws.com/images.cocodataset.org/','https://huggingface.co/datasets/merve/coco/resolve/main/']:
        url=source+'val2017/'+path.name
        cp=subprocess.run(['curl','-fsSL','--max-time','20',url],capture_output=True)
        h=hashlib.sha256(cp.stdout).hexdigest()
        hist.append([url,cp.returncode,cp.stderr.decode(errors='replace'),len(cp.stdout),h])
        if cp.returncode:continue
        try:
            im=Image.open(io.BytesIO(cp.stdout))
            im.load()
            assert im.size==(r['width'],r['height'])
        except Exception as err:
            hist[-1].append(repr(err))
            continue
        path.open('xb').write(cp.stdout)
        return i,h,hist
    return i,None,hist
missing=[]
with cf.ThreadPoolExecutor(8) as pool:
    for future in cf.as_completed([pool.submit(fetch,i) for i in ids]):
        i,h,history=future.result()
        emit('source',image=i,sha=h,license=index[i]['license'],history=history)
        if h is None:missing.append(i)
        else:
            assert h not in old
            old.add(h)
report=dict(unique=len(old)-544,missing=missing)
(out/'summary.json').open('x').write(json.dumps(report))
print(report)
