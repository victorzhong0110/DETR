"""P34. Forecast changed-batch precision without any new forward pass."""
import json
import math
import signal
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.stats import binom, binomtest, nct, t

from experiment_log import active, emit, native

signal.alarm(120)
root = active()
p = json.loads((root / 'plan.json').read_bytes())
files = {k: Path(v) for k, v in p['inputs'].items()}


def events(name, phase):
    return [e for f in sorted(files[name].glob('events-*.jsonl'))
            for e in map(json.loads, f.open()) if e['phase'] == phase]


images = json.loads(files['subset'].read_bytes())['images']
ids = [r['id'] for r in images]
assert len(ids) == len(set(ids)) == len(set(r['file_name'] for r in images)) == 640
assert [e['step'] for e in events('m40', 'alternative')] == list(range(512))
assert [e['image'] for e in events('n40', 'feature')] == ids[32:128]+ids[512:]
assert [e['image'] for e in events('p04', 'alternative')] == ids[128:160]
assert [e['image'] for e in events('p04', 'probe')] == ids[512:]
for lo, hi, role in [(0,32,'threshold'), (32,128,'N40'), (128,160,'P04'),
                     (160,384,'unused_head'), (384,512,'reserve_or_head'), (512,640,'P128')]:
    emit('inventory', step=lo, end=hi, role=role, ids=ids[lo:hi],
         in_prior_bias_assignment=hi <= 512, license=[r['license'] for r in images[lo:hi]])
batch = events('n40','batch')+events('p04','batch')
assert [e['step'] for e in batch[-8:]] == list(range(128,160,4))
used = [e for e in batch if e.get('changed',True)]
assert len(used) == len(set(e['step'] for e in used)) == 20
assert all(e['step'] in range(32,160,4) for e in used)
x = np.array([e['delta'][0] for e in used])
assert abs(x.mean()-json.loads((files['p04']/'summary.json').read_bytes())['extended']['mean'][0]) < 1e-10
for e in used:
    i=e['step']
    emit('planning_sample', step=i, ids=ids[i:i+4], delta=e['delta'])
sd = x.std(ddof=1)
rate = len(x)/32
bound = binomtest(len(x),32).proportion_ci()
leave = [float(np.delete(x,i).std(ddof=1)) for i in range(len(x))]
emit('dispersion', sample_sd=sd, leave_one_out=leave, rate=rate, rate95=list(bound))


def power(n, effect, sigma=sd):
    critical = t.ppf(.975,n-1)
    nc = effect*math.sqrt(n)/sigma
    return nct.sf(critical,n-1,nc)+nct.cdf(-critical,n-1,nc)


def needed(d, sigma=sd):
    lo,hi = 2,10000
    while hi-lo>1:
        mid=(hi+lo)//2
        if power(mid,d,sigma)>=.8:
            hi=mid
        else:
            lo=mid
    return hi


delta = p['parameters']['delta']
target = needed(delta)
requirements=[]
for diff in [.025,delta,.10]:
    n=needed(diff)
    m=math.ceil(n/rate)
    while binom.sf(n-1,m,rate)<.9:
        m+=1
    res=dict(effect=diff, effective=n, mean_batches=math.ceil(n/rate), batches90=m,
             rate_lower_batches=math.ceil(n/bound.low), loo_range=[needed(diff,min(leave)),needed(diff,max(leave))])
    requirements.append(res)
    emit('requirement', **res)
projections=[]
for capacity, prior, role in [(32,0,'128_additional'),(56,0,'reserve128'),(88,0,'reuse_probe'),
                             (88,20,'pool_with_pilot')]:
    for assumption, new in [('low_rate',math.floor(capacity*bound.low)),
                            ('pilot_rate',round(capacity*rate)),('all_change',capacity)]:
        n = new+prior
        res=dict(role=role,raw=capacity,assumption=assumption,effective=n,
                 half_width=t.ppf(.975,n-1)*sd/math.sqrt(n),
                 mde80=brentq(lambda d:power(n,d)-.8,.00001,2.),
                 power05=power(n,delta),power10=power(n,.1),
                 p_reach_at_pilot=binom.sf(target-prior-1,capacity,rate))
        projections.append(res)
        emit('projection', **res)
out=native(dict(sd=sd,rate=rate,rate95=list(bound),requirements=requirements,
                projections=projections,eligible_fresh_probe=round(56*rate)>=target,
                eligible_reused_probe=round(88*rate)>=target,unused_for_m40=0))
(root/'outputs'/'summary.json').open('x').write(json.dumps(out,allow_nan=False)+'\n')
print(out)
