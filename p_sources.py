"""Restore external materials by known hash, never repair P01 in place."""
import hashlib
import json
from pathlib import Path
import subprocess
from experiment_log import active, emit

inputs = json.loads((active()/'plan.json').read_bytes())['inputs']
out = active()/'outputs'
base = Path('../data')
base.mkdir(exist_ok=True)
split = json.loads(Path(inputs['split']).read_bytes())
subset = json.loads(Path(inputs['subset']).read_bytes())['images']
t = [r['id'] for r in subset]
assert len(split) == len(set(split)) == 5000
assert not (set(split) & set(t)) and len(set(t)) == len(t)
emit('split', d=split[:512], t=t[128:160], old_d=list(range(256)),
     unique_val=len(split), unique_train_sub=len(t), overlap=0)
for name, spec in json.loads((active()/'plan.json').read_bytes())['sources'].items():
    f = base/name
    if f.exists():
        assert hashlib.sha256(f.read_bytes()).hexdigest() == spec['sha']
        emit('existing', file=str(f), sha=spec['sha'])
        continue
    for url in spec['urls']:
        result = subprocess.run(['curl','--max-time','120','-fsSL',url],capture_output=True)
        digest = hashlib.sha256(result.stdout).hexdigest()
        emit('source',url=url,rc=result.returncode,stderr=result.stderr.decode(errors='replace'),
             file=str(f),n=len(result.stdout),sha=digest,match=digest == spec['sha'])
        if not result.returncode and digest == spec['sha']:
            f.open('xb').write(result.stdout)
            break
    if not f.exists():
        print('missing',name)
