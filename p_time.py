"""Input-resident first-layer timing with a same-work, different-batching control."""
from p_eval import *
import os
torch.set_num_threads(3)
l=model().transformer.encoder.layers[0]
emit('host',affinity=sorted(os.sched_getaffinity(0)),threads=torch.get_num_threads(),load=os.getloadavg())
stats=defaultdict(list)
with torch.inference_mode():
    for i in range(12):
        state=unpack(P['cache']/('state'+str(i)))
        m,p=[torch.tensor(state[k]) for k in ('m','p')]
        n=len(m)//4*4
        m,p=m[:n],p[:n]
        def invoke(mode):
            if mode=='batch':
                x,y=[u.view(2,-1,256).transpose(0,1).contiguous() for u in (m,p)]
                return l(x,pos=y).transpose(0,1).reshape(n,1,256)
            chunks={'full':[n],'half':[n//2,n//2],'unequal':[n//4,n*3//4]}[mode]
            return torch.cat([l(x,pos=y) for x,y in zip(m.split(chunks),p.split(chunks))])
        refs={k:invoke(k) for k in ['full','batch','half','unequal']}
        diff=float((refs['batch']-refs['half']).abs().max())
        assert diff<.001
        emit('warm',step=i,n=n,error=diff)
        for j in range(10):
            order=['full','unequal','half','batch']
            if j%2:order.reverse()
            durations={}
            for arm in order:
                t=time.perf_counter_ns()
                output=invoke(arm)
                durations[arm]=time.perf_counter_ns()-t
                assert torch.isfinite(output).all()
            emit('pair',step=i,pair=j,order=order,ns=durations,n=n,load=os.getloadavg())
            for k in ['half','unequal','batch']:
                stats[str(j%2)+k].append(durations[k]/durations['full'])
report({k:np.median(np.array(v).reshape(12,5),1) for k,v in stats.items()})
