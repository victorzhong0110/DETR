from next_run import R,run
import json,sys
def read(f):return json.load(open(f))
def launch(name,file,mode,parent,inputs,question,change,metric,decision,budget,seed=42,**params):
 f=next((d for d in R.glob('20261228T*') if (d/'end.json').exists() and read(d/'end.json')['status']=='completed' and read(d/'plan.json').get('parameters',{}).get('label')==name),None)
 if f:return f.name
 return run(name,file,mode,parent,dict(inputs,protocol='confirm.md'),question,change,metric,decision,budget,seed,label=name,**params)
source=R/'20261228T201819Z-c535523b0ec1'/'outputs/subset.json'
caches=sorted(d for d in R.iterdir() if (d/'end.json').exists() and read(d/'start.json')['argv'][1:]==['frozen.py','train'] and read(d/'end.json')['status']=='completed')
assert len(caches)==4
data={f'cache{i}':d/'outputs' for i,d in enumerate(caches)}
par=caches[-1].name
if sys.argv[1]=='match':
 for mode in ['best','swap','mix']:
  launch('match-'+mode,'local_match.py',mode,par,dict(data,subset=source,weights='../data/model.pth'),'E07 近似平局是否有更好的单步监督？','仅更新分类头副本，'+mode,'P128步后统一损失差','比最优指派损失更低才有局部支持。重置批次分列，不能推长期AP。','8批每批一步')
else:
 lab=launch('train-labels','scoring.py','labels',par,dict(data,subset=source),'校准头标签生成','原排序贪心同类匹配','样本和有效数','仅训练集合内使用','640图')
 samples=R/lab/'outputs'
 def fit(arm,seed,a,b,parent):
  add={'restore':R/parent/'outputs/summary.json'} if a else {}
  return launch(f'score-{arm}-{seed}-{b}','scoring.py','fit',parent,dict(data=samples,**add),'Q23 是否可保序降低ECE？',arm+'标量校准头，AdamW 0.03。仅更新附加参数。','P128 ECE 与 BCE','BCE低于初值才续训。8步为工程检查，重置后独立训练。',f'第{a+1}至{b}步',seed,arm=arm,begin=a,end=b)
 final={}
 for arm in ['temp','affine']:
  small=fit(arm,42,0,8,lab)
  pilot=fit(arm,42,0,32,small)
  q=read(R/pilot/'outputs/summary.json')
  if q['probe']['bce']<q['baseline']['bce']:
   final[arm]=R/fit(arm,42,32,128,pilot)/'outputs/summary.json'
 assert final
 choice=launch('score-select','scoring.py','select',lab,dict(final,samples=samples),'选定唯一确认对象','只读取P128和训练末状态','ECE、BCE','BCE下降且ECE最低，冻结误报阈值','一次选择')
 arm=read(R/choice/'outputs/summary.json')['winner']
 for seed in [137,2027]:fit(arm,seed,0,128,choice)
