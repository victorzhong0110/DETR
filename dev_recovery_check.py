"""Audit the interrupted N35 export without regenerating predictions or metrics."""
import hashlib
import json
import math
from pathlib import Path
from experiment_log import active, emit

root = active()
cfg = json.loads((root / 'plan.json').read_bytes())
source = Path(cfg['inputs']['original'])
plan = json.loads((source / 'plan.json').read_bytes())
assert plan['protocol'] == 'N35'
assert json.loads((source / 'end.json').read_bytes())['status'] == 'incomplete'
inventory = list(map(json.loads, (source / 'inputs.jsonl').open()))
for row in inventory:
    file = Path(row['file'])
    assert hashlib.sha256(file.read_bytes()).hexdigest() == row['sha256']
    assert file.is_relative_to(cfg['inputs'][row['role']])
emit('manifest', files=len(inventory))
obs = [json.loads(line) for file in sorted((source / 'outputs').glob('events-*.jsonl'))
       for line in file.open()]
data = [e for e in obs if e['phase'] == 'jackknife']
arms = {e['arm']: e['aps'] for e in data}
assert len(data) == len(arms) == 8
assert set(arms) == set(plan['arms'])
summary = json.loads((source / 'outputs/summary.json').read_bytes())
result = {}
for arm, values in arms.items():
    assert len(values) == 128 and all(math.isfinite(x) for x in values)
    delta = [x - y for x,y in zip(values, arms['base'], strict=True)]
    result[arm] = [min(delta), max(delta), sum(x > 0 for x in delta)]
    emit('checked', arm=arm, differences=delta, extrema_and_positive=result[arm])
assert result == summary
out = dict(checked=8, rows=1024, inputs=len(inventory), extrema_and_positive=result,
           missing_finish=not any(e['phase']=='finish_test' for e in obs))
(root / 'outputs' / 'summary.json').open('x').write(json.dumps(out))
print(out)
