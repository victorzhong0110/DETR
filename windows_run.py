from first import *
def trial(a,inputs,parent=None):return run(a,'windows.py','E04 密度选窗能否超过轮换和最高分','小目标AP，整体AP，覆盖','密度比轮换高1点且整体不降0.5才值得继续，四窗另列','D64 G0 与四角各一次，后续仅重放',inputs,parent)
p=trial('windows',val)
for a in ['lower','rotate','highest','density','allfour']:trial(a,dict(ann=val['ann'],ids=val['ids'],cache=R/p/'outputs'),p)
