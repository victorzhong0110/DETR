from first import *
p='20261229T030711Z-5e1760fcaa7a'
def runarm(a):
 enc=a in ['energy','random','oracle'];dyn=a in ['denseK','permK']
 inputs=dict(ann=val['ann'],ids=val['ids'],ref=R/p/'outputs')
 if dyn:inputs.update(small=R/arms['top25']/'outputs',large=R/arms['top75']/'outputs')
 else:inputs.update(weights=val['weights'],prefix='../data/prefix')
 return run(a,'intervene.py','E06 后五层保留30%更新，响应是否优于随机' if enc else 'E05 数量、去重、分数十分位及跨图配额谁能改善独立覆盖','小目标AP、中心落框覆盖' if enc else '匹配独立覆盖、重复、AP','主差至少1点且总AP不降0.5点，仅探索。Oracle只作诊断。','D32 单臂' if enc else 'D64 单臂，密度对照共用top25和75',inputs,p)
arms={}
for a in ['energy','random','oracle','top25','top75','distinct25','distinct75','strata50','denseK','permK']:arms[a]=runarm(a)
