from extra_run import *
run('rtcache','rtcache.py','E14 对照 PekingU/rtdetr_r50vd 原生 640 输入与 DETR','统一 COCOeval AP、APS','D64 各自原生打分后每图每类上限100。差0.5仅作筛选，另对齐每图100。','64 验证及256训练探针图各一次',dict(base,rt='../data/rt',val='../data/dev',train='../data/pics/train',ann='../data/val.json'))
