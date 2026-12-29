from extra_run import *
p='20261229T030820Z-886c86a6ac33'
for arm in ['k1','missing','ignore','k5','dual','isolated','private','noTeacher','teachAll','teachBest','teachRand','free','persist','randpersist']:
 data=dict(subset=base['subset'],features='../data/tcache',source=R/p/'outputs')
 if arm=='randpersist':data['persist']=R/pers/'outputs'
 parent=p if arm=='k1' else (pers if arm=='randpersist' else ref)
 z=run(arm,'paired_heads.py','E07 指派保留，E09 正例数量与共享，E10 末层教第三层，E13 随机隐藏与负项忽略。各自对照free、k1、noTeacher、k1。','P128 AP，重复、改配与退化诊断','AP增加0.5仅作筛查，门控需超过等量随机。E07 分母不足不判。','冻结DETR，学习92个分类及4个回归偏置，AdamW .003 裁剪.1，32步每步4图。指派探针T前32，近似阈值沿用.13517。',data,parent)
 if arm=='persist':pers=z
 if arm=='k1':ref=z
