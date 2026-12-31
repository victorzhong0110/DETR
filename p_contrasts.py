"""Secondary contrasts only. Keep the original primary rules intact."""
from screen import *
from experiment_log import native
import signal
signal.alarm(90)
raw=unpack(P['direction']/'resamples')
summary=json.loads((P['direction']/'summary.json').read_bytes())
interaction={}
for key in raw.files:
    assert abs(raw[key][0,0]-summary['metrics'][key]['AP'])<1.e-6
for layer in '456':
    diff=raw['both'+layer]-raw['norm'+layer]-raw['direction'+layer]+raw['full']
    pack('delta'+layer,draws=diff)
    interaction[layer]=dict(observed=diff[0],interval=np.quantile(diff[1:],[.025,.975],axis=0))
    emit('combination',layer=layer,summary=interaction[layer])
data=json.loads((P['time']/'summary.json').read_bytes())
timing=[]
for order in ['0','1']:
    h,u,b=[np.array(data[order+k]) for k in ['half','unequal','batch']]
    trend=(h<u)&(u<1)
    gap=b-h
    emit('order',order=order,trend=trend,gap=gap)
    timing.append(dict(medians=np.median([h,u,b],axis=1),ordered=trend.sum(),batchFaster=(gap<0).sum(),batchSlower=(gap>0).sum(),medianDiff=np.median(gap)))
save(native(dict(interaction=interaction,timing=timing)))
