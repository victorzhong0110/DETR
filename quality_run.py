from extra_run import *
p='20261229T030823Z-bb67f9946766'
for a in ['baselineRT','Q10','Q11','Q00','Q01','focal','qfl','vfl','double']:
 z=run(a,'quality.py','E08、E15 RT-DETR-R50vd sigmoid 头，固定原指派，IoU指数1/0.75 × 置信指数0/0.25。另比较焦点损失及加倍、QFL、VFL。','P128 AP，APS，计算两种IoU指数下的置信条件差','同a的b效应0.5点作筛查，交互以a=.75减a=1，不能推断显著性。','每类学习正增益和偏置，固定框。原始匹配代价2/5/2，正项按目标数归一。AdamW .003，32×4，裁剪.1。baselineRT零步。',dict(subset=base['subset'],rtcache='../data/rth',source=R/p/'outputs'),p if a=='baselineRT' else ref)
 if a=='baselineRT':ref=z
