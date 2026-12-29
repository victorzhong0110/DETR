import os,json,subprocess,sys
from experiment_log import active
p=json.load(open(active()/'plan.json'))['parameters']
jobs=[subprocess.Popen([sys.executable,'frozen.py',sys.argv[1]],env=dict(os.environ,WORKER=str(i))) for i in range(p['workers'])]
rc=[q.wait() for q in jobs]
print('workers',rc)
assert not any(rc)
