from extra_run import *
run('tc','traincache.py','E07 E09–13 配对探针的共同零步基线','P128 AP、APS','固定同一个320/533基线，不和800尺度读数混比','前128图与P128各一次，另保存C4分组均值与C5表征供重算',dict(subset=base['subset'],weights='../data/model.pth',pics='../data/pics/train'))
