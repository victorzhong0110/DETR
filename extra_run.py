import json,subprocess,sys,os
from pathlib import Path
R=Path('experiments/runs')
def run(tag,file,q,metric,rule,budget,inputs,parent=None,**params):
 plan=dict(kind='engineering' if 'fetch' in tag else 'research',question=q,baseline='DETR R50 e632da11 frozen, paired default arm',change=tag,metric=metric,decision_rule=rule,stop_rule=budget+'。非有限或输入不全停止，重试另记。',dataset='COCO 2017 bbox',split='ab82d75 预定 val D256，train T512 前128及 P128，禁用 V4000',seed=42,inputs={k:str(v) for k,v in inputs.items()},parameters=params,upstream='ab82d75df49ea5e7f83a81430c5ce4e3275204d5')
 p=Path('experiments/plans/x-'+tag+'.json');p.parent.mkdir(exist_ok=True)
 p.open('x').write(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
 subprocess.run(['git','add',str(p)],check=True);subprocess.run(['git','commit','-qm','Register '+tag],check=True)
 old=set(R.glob('*'))
 subprocess.run(['python3','ledger.py','run','--plan',str(p)]+(['--parent',str(parent)] if parent else [])+['--','python3',file,tag],check=True,env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='3'))
 d,=set(R.iterdir())-old
 return d.name
base=dict(ids='../data/images.json',subset='../data/subset.json')
if __name__=='__main__':run('fetch','extra_fetch.py','恢复原图','图像数量、哈希','缺失不替换','512 张，每图至多三次请求',base)
