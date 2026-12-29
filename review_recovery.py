from experiment_log import active,emit
import json,numpy as np
from pathlib import Path
out=active()/'outputs'
P=json.load(open(active()/'plan.json'))['inputs']
table={}
for run,path in sorted(P.items()):
 d=Path(path)
 a=json.load(open(d/'plan.json'))['change']
 status=json.load(open(d/'end.json'))['status']
 f=d/'outputs/summary.json'
 v=json.load(f.open()) if f.exists() else {}
 if '32' in v:v=v['32']
 ev=[x for p in sorted((d/'outputs').glob('events*.jsonl')) for x in map(json.loads,p.open())]
 for phase,key in [('auxgrad','cosine'),('oracle','gain'),('step','norm')]:
  values=[x[key] for x in ev if x['phase']==phase and key in x]
  if values:v[key+'_mean']=np.mean(values);v[key+'_count']=len(values);v[key+'_zero']=values.count(0)
 emit('arm',run=run,arm=a,status=status,metrics=v)
 if status=='completed':
  assert a not in table
  table[a]=v
 print(run[9:15],a,status,*(str(k)+'='+str(round(x,5) if isinstance(x,float) else x) for k,x in v.items() if k in ('AP','APS','hits','dup','covered','retained','switch','cosine_mean','gain_zero','conflict','auxpos','teach')))
res={}
for key,arms in {'quality':['Q10','Q11','Q00','Q01'],'transfer':['none','neck','encoder','both']}.items():
 a,b,c,d=[table[t]['AP'] for t in arms]
 res[key]=[b-a,d-c,(d-c)-(b-a)]
 emit('contrast',name=key,arms=arms,effects=res[key])
print(res)
(out/'review.json').open('x').write(json.dumps(dict(table=table,effects=res),allow_nan=False))
