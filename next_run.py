import sys,json,subprocess,os
from pathlib import Path
R=Path('experiments/runs')
S=R/'20261228T193550Z-e19f136dcbcf'/'outputs'
def run(name,file,mode,parent,inputs,question,change,metric,decision,budget,seed=42,**params):
 f=Path('experiments/plans')/(name+'.json')
 plan=dict(kind='research',question=question,baseline='COCO DETR-R50 frozen e632da11, non-DC5, eval FP32, 100 queries',change=change,metric=metric,decision_rule=decision,stop_rule=budget+'。输入缺失、非有限、等价检查失败即停，保留记录。',seed=seed,dataset='COCO 2017 bbox',split='val2017 预定 SHA256 顺序。0–255 开发、1000–4999 留出。train2017 另用 detr-train-v1。',inputs={k:str(v) for k,v in inputs.items()},external_weights=True,source='https://dl.fbaipublicfiles.com/detr/detr-r50-e632da11.pth',parameters=params)
 f.open('x').write(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
 subprocess.run(['git','add',str(f)],check=True);subprocess.run(['git','commit','-m','Freeze '+name],check=True)
 before=set(R.iterdir())
 subprocess.run(['python3','ledger.py','run','--plan',str(f),'--parent',parent,'--','python3',file,mode],check=True,env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='4'))
 d,=set(R.iterdir())-before
 return d.name
if __name__=='__main__':
 for mode,n in [('identity',8),('top',64),('distinct',64),('self',32)]:
  parent='20261228T193721Z-5d73740b9e10' if mode=='identity' else prev
  prev=run('tail-'+mode,'tail.py',mode,parent,dict(images='../data/images',weights='../data/model.pth',ann='../data/ann2.json',ids=S/'images.json',part1=R/'20261228T193721Z-5d73740b9e10'/'outputs',part2=R/'20261228T193744Z-57cdbf28ebe3'/'outputs'), 'E05/E06 第三层后查询集合如何影响覆盖及重复？',mode+'：identity保留100，top前50，distinct同类0.7去重补足50，self仅同槽自注意力。重算相同前缀避免保存巨大中间态。','末层同类C@.50、重复、AP、双命中近邻损失','全量偏差≤1e-5且类一致。distinct对top覆盖至少+1pp才支持。self对原版看重复和召回。AP差0.5点。',str(n)+'张各一次前缀与一次尾段',n=n)
