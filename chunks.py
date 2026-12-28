import sys,subprocess,json,time
from pathlib import Path
s='20261228T193550Z-e19f136dcbcf'
l='experiments/runs/'+s+'/outputs/images.json'
rows=json.loads(Path(l).read_bytes())
for a,b in [(8,96),(96,176),(176,256)]:
 files=[f"{i}=../data/images/"+rows[i]['file_name'] for i in range(a,b)]
 for _ in range(90):
  if all(Path(f.split('=')[1]).is_file() for f in files):break
  time.sleep(4)
 subprocess.run(['python3','launch.py','export'+str(a),'export','20261228T193721Z-5d73740b9e10','逐层缓存D256','固定顺序零基下标区间[%d,%d)'%(a,b),'每图6层100槽FP32','严格校验尺寸与有限性，一张仅一次前向','list='+l,'weights=../data/model.pth',*files],check=True)
