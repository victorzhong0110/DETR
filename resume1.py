from next_run import R,S,run
import sys,time,json
from pathlib import Path
stage=sys.argv[1];tr=stage=='train'
source=R/'20261228T201819Z-c535523b0ec1'/'outputs/subset.json' if tr else S/'split.json'
ids=[r['id'] for r in json.load(open(source))['images']] if tr else json.load(open(source))[1000:]
par='20261228T210313Z-72e126c27610'
for a,b in ([(0,64),(64,256),(256,512),(512,640)] if tr else [(0,100),(100,200),(200,400)]+[(i,i+600) for i in range(400,4000,600)]):
 if a<2200:continue
 inputs={str(i):Path('../data')/stage/f'{ids[i]:012}.jpg' for i in range(a,b)}
 for _ in range(1500):
  if all(f.exists() for f in inputs.values()):break
  time.sleep(3)
 par=run('resume1-'+stage+str(a),'fanout.py',stage,par,dict(inputs,weights='../data/model.pth',source=source,protocol='confirm.md',entry='frozen.py'),'冻结模型缓存以支持配对比较',stage+f'固定下标[{a},{b})，仅前向','各图原始张量及前向时间','每图恰有100个有效槽且为有限数',f'{b-a} 张单次',a=a,b=b,threads=2,workers=(1 if a<200 else 2 if a==200 else 3))
