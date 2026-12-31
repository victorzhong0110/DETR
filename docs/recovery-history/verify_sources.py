import json,subprocess,sys
from pathlib import Path
paths=sorted(Path('experiments/runs').glob('*/start.json'))
for p in paths:
 s=json.loads(p.read_bytes())
 tree=subprocess.check_output(['git','-C',sys.argv[1],'rev-parse',s['source_commit']+'^{tree}'],text=True).strip()
 if tree!=s['source_tree']:raise ValueError(p)
print(len(paths),'source trees verified')
