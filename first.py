from extra_run import *
val=dict(ann='../data/val.json',ids='../data/images.json',pics='../data/dev',weights='../data/model.pth')
if __name__=='__main__':run('prefix','screen.py','E05 E06 复算可否对齐原基线','AP 和匹配目标数','对照此前361/417，偏差需查明','D64 每图一次',val)
