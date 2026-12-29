import subprocess,json,sys,hashlib,io,concurrent.futures
from pathlib import Path
from PIL import Image
from experiment_log import active,emit
out=active()/'outputs';cfg=json.load(open(active()/'plan.json'));P={k:Path(v) for k,v in cfg['inputs'].items()}
stage=sys.argv[1];tr=stage=='train'
if stage=='split':
 data=json.loads(P['source'].read_bytes());assert len(data['images'])==118287
 rows=sorted(data['images'],key=lambda x:(hashlib.sha256(f"detr-train-v1|42|{x['id']}".encode()).digest(),x['id']))[:640]
 valid={x['id'] for x in rows}
 for i,r in enumerate(rows):emit('split',step=i,image=r['id'],file=r['file_name'])
 (out/'subset.json').write_text(json.dumps(dict(images=rows,categories=data['categories'],annotations=[{k:a[k] for k in ('id','bbox','area','image_id','iscrowd','category_id')} for a in data['annotations'] if a['image_id'] in valid])))
 sys.exit()
rows=json.loads(P['source'].read_bytes())['images']
if not tr:
 lut={r['id']:r for r in rows}
 rows=[lut[i] for i in json.load(open(P['split']))[1000:]]
assert len(rows)==(640 if tr else 4000)
dest=Path('../data')/stage;dest.mkdir(exist_ok=True)
def get(row):
 j,i=row;name=i['file_name'];path=dest/name;log=[]
 urls=['https://s3.amazonaws.com/images.cocodataset.org/train2017/','https://images.cocodataset.org/train2017/'] if tr else ['https://huggingface.co/datasets/merve/coco/resolve/main/val2017/','https://s3.amazonaws.com/images.cocodataset.org/val2017/']
 for url in urls:
  if path.exists():break
  r=subprocess.run(['curl','-fsSL','--max-time','40',url+name],capture_output=True)
  log.append([url+name,r.returncode,r.stderr.decode()])
  if not r.returncode:
   try:
    im=Image.open(io.BytesIO(r.stdout));im.load()
    if im.size==(i['width'],i['height']):path.open('xb').write(r.stdout)
   except Exception as e:log.append(str(e))
 return dict(step=j,name=name,attempts=log,sha256=hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None)
with concurrent.futures.ThreadPoolExecutor(12) as pool:
 results=[]
 for x in pool.map(get,enumerate(rows)):
  results.append(x);emit('fetch',**x)
  if len(results)%100==0:print(len(results),sum(bool(a['sha256']) for a in results))
(out/'manifest.json').write_text(json.dumps(results))
print('missing',sum(not a['sha256'] for a in results));assert all(a['sha256'] for a in results)
