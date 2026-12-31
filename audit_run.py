from first import *
p='20261229T030711Z-5e1760fcaa7a'
rt=Path('../native/experiments/runs/20261229T030823Z-bb67f9946766/outputs')
inputs=dict(ids=val['ids'],ann=val['ann'],ref=R/p/'outputs',rt0=rt/'val0.000.b64',rt1=rt/'val1.000.b64')
for a in ['budgetRT','cut2','cut4','cut6','mixture']:
 d=run(a,'pseudo.py','E14 统一前100，E13 伪标签纯度与召回。教师为RT-DETR。','AP或同类贪心IoU≥0.5精确率和召回，小目标漏检','阈值0.2/0.4/0.6与跨模型配对代价双高斯低均值后验≥0.5。相同图类等量差1pp仅作筛查。','D64，未向学生提供审计真值，非crowd分母，不忽略crowd候选。与原文筛选器有差异。',inputs,p if a=='budgetRT' else ref)
 if a=='budgetRT':ref=d
 if a.startswith('cut'):inputs[a]=R/d/'outputs'
