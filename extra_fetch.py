from experiment_log import active,emit
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
import json,io,subprocess,hashlib
root=active()
P=json.load(open(root/'plan.json'))['inputs']
rows=[('val',r) for r in json.load(open(P['ids']))[:256]]+[('train',r) for r in json.load(open(P['subset']))['images'][:128]+json.load(open(P['subset']))['images'][512:]]
def get(pair):
 group,r=pair
 path=Path('../data/pics')/group/r['file_name'];path.parent.mkdir(parents=True,exist_ok=True)
 log=[]
 for url in ['https://s3.amazonaws.com/images.cocodataset.org/','https://images.cocodataset.org/','https://huggingface.co/datasets/merve/coco/resolve/main/val2017/' if group=='val' else 'https://s3.amazonaws.com/images.cocodataset.org/']:
  if path.exists():break
  u=url+('' if 'huggingface' in url else group+'2017/')+path.name
  a=subprocess.run(['curl','-fsSL','--max-time','35',u],capture_output=True)
  log.append([u,a.returncode,a.stderr.decode()])
  if a.returncode==0:
   try:
    im=Image.open(io.BytesIO(a.stdout));im.load();assert im.size==(r['width'],r['height'])
    path.write_bytes(a.stdout)
   except Exception as e:log.append(str(e))
 return dict(file=str(path),attempts=log,sha=hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else '')
with ThreadPoolExecutor(18) as pool:
 for i,item in enumerate(pool.map(get,rows)):emit('download',step=i,**item)
assert all((Path('../data/pics')/g/r['file_name']).exists() for g,r in rows)
