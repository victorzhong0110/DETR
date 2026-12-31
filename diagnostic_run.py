from first import *
p='20261229T030711Z-5e1760fcaa7a'
cache=next(R.glob('20261229T030734Z-*/outputs'))
run('coarse','diagnostics.py','E03 Q29 Q31 H03 COCO官方supercategory合并，原槽不重排，未映射类别置于评估表外','D64 AP75与同类独立命中','覆盖增加1pp作为标签粒度敏感信号，AP类别宏平均不可直接比较','仅原始D64，零前向',dict(ann=val['ann'],ids=val['ids'],ref=R/p/'outputs'),p)
run('oracleWindow','diagnostics.py','E04 Q32 A2 逐图真值最高独立命中单窗相对G0','D64 独立命中与APS，零增益图','超过密度1pp才提示选择有余地，禁止部署或用作AP上界','每图4选1，复用D64，仅重放',dict(ann=val['ann'],ids=val['ids'],ref=R/p/'outputs',cache=cache),cache.parent.name)
