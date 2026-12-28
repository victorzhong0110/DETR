from pathlib import Path
import json
from collections import Counter
from experiment_log import active,emit
p=json.loads((active()/'plan.json').read_bytes())
out=active()/'outputs'
summ={};info={};src={}
for k,v in p['inputs'].items():
 if k=='ann':continue
 d=Path(v);src[k]=d.parent.name
 if (d/'summary.json').exists():summ[k]=json.loads((d/'summary.json').read_bytes())
 evs=[json.loads(l) for f in sorted(d.glob('events-*.jsonl')) for l in f.read_text().splitlines()]
 if k.startswith(('layer','nms','flow','top')):
  info[k]={r['image']:r for r in evs}
 if k.startswith(('check','export','reference')):
  f=[r for r in evs if r['phase']=='forward']
  summ[k]=dict(n=len(f),seconds=sum(r['seconds'] for r in f),ordered=[r['step'] for r in f],max_abs=max((r['max_abs'] for r in f if r['max_abs'] is not None),default=None))
 emit('source',name=k,run=src[k],events=len(evs),summary=summ.get(k))
assert sorted(sum([s['ordered'] for k,s in summ.items() if k.startswith(('check','export'))],[]))==list(range(256))
s=summ['flow'];ann={a['id']:a for a in json.loads(Path(p['inputs']['ann']).read_bytes())['annotations']}
m=Counter();groups={}
for im,r in info['flow'].items():
 bins=Counter()
 for j,g in enumerate(r['gt']):
  ar=ann[g]['area'];size='S' if ar<1024 else 'M' if ar<9216 else 'L'
  state=''.join(str(int(str(j) in r['paths'][l])) for l in [2,5])
  bins[size+state]+=1
 for j in set(r['reasons'].values()):bins['images_'+j]+=1
 for key in ['nms7','nms8']:
  old=info['layer6'][im];new=info[key][im]
  bins[key+'removed']=old['kept']-new['kept']
  bins[key+'affected']=int(new['kept']!=old['kept'])
 m.update(bins);emit('by_image',image=im,counts=bins)
for key in 'SML':
 denom=m[key+'11']+m[key+'10']
 groups[key]=dict(n=denom,lost=m[key+'10'],recovered=m[key+'01'],neither=m[key+'00'],rate=m[key+'10']/denom if denom else None)
result=dict(runs=src,summary=summ,extra=m,sizes=groups,loss_rate=s['lost']/(s['lost']+s['both']),fading=s['faded']/s['terminal'])
(out/'review.json').open('x').write(json.dumps(result,ensure_ascii=False,indent=2))
print(groups,m,result['loss_rate'],result['fading'])
