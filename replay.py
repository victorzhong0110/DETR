import json,sys,subprocess,os
from pathlib import Path
root=Path('experiments/runs')
outputs={}
for d in sorted(root.iterdir()):
 if (d/'end.json').exists() and json.loads((d/'end.json').read_text())['status']=='completed':
  start=json.loads((d/'start.json').read_text())
  if start['argv'][1:2]==['stage.py'] and start['argv'][2] in ['check','export']:outputs[d.name]=d/'outputs'
assert len(outputs)==4
inputs=['ann=../data/ann2.json','split=experiments/runs/20261228T193550Z-e19f136dcbcf/outputs/split.json']+['raw'+str(j)+'='+str(d) for j,d in enumerate(outputs.values())]
cases={
 'flow':('Q12 H10 同实例回退与同槽退化','前50同类3到6层及全100槽复查','丢失/早期命中、净追回、双优','20组100实例筛查，1pp为实用差，仅描述'),
 'layer':('Q12 各层AP与覆盖','固定全100槽只换层','COCO AP AR、C、重复、近邻','AP差0.5点与覆盖1pp仅作探索'),
 'top':('Q33 输出限额','只改末层输出上限','AP、C','不外推查询初始化'),
 'nms':('Q04 H02 末层去重','只改逐类阈值0.7或0.8','AP、重复、近邻误伤','0.7为主，AP差0.5点和误伤1pp为实用差'),
 'cal':('Q23 H11 校准','固定预测重标分数','ECE、AP、0.5误报每图召回、跨图排序','严格单调应保留AP，ECE差0.01及AP差0.5点'),
 'gap':('H04 Q26 匹配歧义','逐边禁用重求最优','每改配目标代价间隔','只描述分位及平局，不推学习信号'),
 'coarse':('Q16 混淆','改用COCO超类','前100同类与超类几何C','1pp恢复为线索，不推断重训'),
 'hide':('H01 Q31 模拟漏标','累计舍入删10%随机或最小框','原正槽转负且梯度反向','对照等名额，非真实漏标率'),
 'geo':('H03 扰动标注','平移宽5%或缩放5%','切换率及AP75','相对原标注1pp，不推真实标注质量')}
ops=['flow','layer6','nms7','nms8','calraw','calmono','calglobal','calsize','gap','coarse','random42','random137','random2027','small','left','right','grow','shrink']+['layer'+str(i) for i in range(1,6)]+['top10','top30','top50']
for op in sys.argv[1:] or ops:
 key=next((k for k in cases if op.startswith(k)),'hide' if op.startswith(('random','small')) else 'geo')
 path=Path('experiments/plans')/('d256-'+op+'.json')
 if path.exists() and op!='nms7':continue
 if op=='nms7' and Path('experiments/plans/d256-nms7retry.json').exists():continue
 subprocess.run(['python3','launch.py','d256-'+op+('retry' if op=='nms7' else ''),'replay'+op,'20261228T194423Z-167ed3ed9b48' if op=='nms7' else list(outputs)[-1],*cases[key],*inputs],check=True,env=dict(os.environ,OPENBLAS_NUM_THREADS='1'))
