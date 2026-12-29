import json,copy
import numpy as np
from pycocotools.coco import COCO
from pycocotools.cocoeval import COCOeval
from experiment_log import active,emit
from pathlib import Path
p=json.loads((active()/'plan.json').read_text())
P={k:Path(v) for k,v in p['inputs'].items()}
def scores(k):return {r['image']:np.array(r['scores']) for f in P[k].glob('events*') for r in map(json.loads,f.read_text().splitlines()) if r['phase']=='mapped'}
raw=scores('original');bins=scores('calibrated')
assert len(raw)==128 and set(raw)==set(bins)
keys=sorted(set((v,raw[i][j]) for i,vs in bins.items() for j,v in enumerate(vs)))
rank={k:(j+1)/len(keys) for j,k in enumerate(keys)}
gt=COCO(str(P['ann']));pred=[]
ids=json.load(open(P['split']))
for i,k in enumerate(ids[128:256],128):
 a=np.load(next(d/f'{i:03}.npy' for r,d in P.items() if r.startswith('raw') and (d/f'{i:03}.npy').exists()))[-1]
 c=a[:,:91].argmax(1)
 b=a[:,92:].astype(float);b[:,:2]-=b[:,2:]/2;b*=([gt.imgs[k]['width'],gt.imgs[k]['height']]*2)
 z=[rank[v,raw[k][j]] for j,v in enumerate(bins[k])]
 emit('rank',image=k,rank_scores=z,unique=int(len(set(bins[k]))))
 for j in np.argsort(-np.array(z),kind='stable'):pred.append(dict(image_id=k,category_id=int(c[j]),bbox=b[j].tolist(),score=z[j]))
e=COCOeval(gt,gt.loadRes(pred),'bbox');e.params.imgIds=ids[128:256];e.evaluate();e.accumulate();e.summarize()
result=dict(AP=e.stats[0],AP50=e.stats[1],AP75=e.stats[2],unique_bin=len(set(np.concatenate(list(bins.values())))),unique_rank=len(keys))
(active()/'outputs'/'summary.json').open('x').write(json.dumps(result))
print(result)
