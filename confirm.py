from next_run import run,S,R
from pathlib import Path
import json
def read(p):return json.load(open(p))
def ids():
 for d in sorted(R.glob('2026*')):
  if (d/'end.json').exists() and read(d/'end.json')['status']=='completed':yield d
runs={read(d/'plan.json').get('parameters',{}).get('label',d.name):d for d in ids()}
chosen=runs['score-select']/'outputs/summary.json'
arm=read(chosen)['winner']
cache={k:d/'outputs' for d in ids() if read(d/'start.json')['argv'][1:]==['fanout.py','hold'] for k in ['cache'+d.name]}
assert len(cache)==9
spans=sorted((read(p.parent/"plan.json")["parameters"]["a"],read(p.parent/"plan.json")["parameters"]["b"]) for p in cache.values())
assert [i for a,b in spans for i in range(a,b)]==list(range(4000))
for seed in [0,42,137,2027]:
 name='confirm-'+str(seed)
 if name in runs:continue
 inputs=dict(cache,ann='../data/ann2.json',split=S/'split.json',choice=chosen,protocol='confirm.md',scoring='scoring.py')
 if seed:
  parent=runs[f'score-{arm}-{seed}-128'].name
  inputs['params']=R/parent/'outputs/summary.json'
 else:
  parent=runs['score-select'].name
  inputs.update(photos='../data/hold',manifest=R/'20261228T201823Z-53acceaf44f2'/'outputs/manifest.json')
 run(name,'holdout.py','apply' if seed else 'base',parent,inputs,'V4000 选定校准头能否保序并降低ECE？','严格冻结评分头参数和P128阈值。'+str(seed),'ECE降幅、顺序、AP、实际误报与召回','三个种子区间下界各超过0.01且全序保留。图像配对bootstrap种子42。','V4000一次评估，各训练种子独立记录，2000个配对重抽',seed=seed or 42,label=name)
