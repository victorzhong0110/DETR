"""Check archived M/N inputs, parent and result links. Run at repository root."""
import hashlib
import json
import subprocess
from collections import Counter
from functools import lru_cache
from pathlib import Path


@lru_cache(None)
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inspect():
    root=Path('experiments/runs')
    counts=Counter()
    for d in sorted(root.iterdir()):
        if not d.is_dir(): continue
        start=json.loads((d/'start.json').read_bytes())
        end=json.loads((d/'end.json').read_bytes())
        plan=json.loads((d/'plan.json').read_bytes())
        key=plan.get('protocol','')
        counts[end['status']]+=1
        if not key.startswith(('M','N')) or d.name<'20261229T232742Z': continue
        prefix='resolve-' if key.startswith('M') else 'dev-'
        src=Path('experiments/plans')/(prefix+key+'.json')
        assert json.loads(src.read_bytes())==plan,key
        parent=start['parent']
        if parent: assert (root/parent/'end.json').exists(),key
        if key.endswith(('R','S')): assert parent==plan['parent'] and parent,key
        if end['status']=='completed':
            json.loads((d/'outputs/summary.json').read_bytes())
        if key.startswith('N'):
            sha=start['source_commit']
            tree=subprocess.check_output(['git','rev-parse',sha+'^{tree}'],text=True).strip()
            assert tree==start['source_tree']
        files=0
        if end['status']=='registration_error':
            assert (d/'recorder-error.txt').is_file() and not (d/'inputs.jsonl').exists()
            print(key,d.name,'registration_error',parent,start['source_commit'])
            continue
        for record in map(json.loads,(d/'inputs.jsonl').open()):
            path=Path(record['file'])
            if not path.is_file() and str(path).startswith('../'):
                counts['external_missing']+=1
                continue
            assert digest(path)==record['sha256'],(key,path)
            files+=1
        counts['checked_inputs']+=files
        print(key,d.name,end['status'],files,parent or '-',start['source_commit'])
    print(dict(counts))


if __name__=='__main__':
    inspect()
