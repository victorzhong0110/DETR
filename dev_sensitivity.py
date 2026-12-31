"""Sensitivity to single-image deletion on the common P128."""
from resolution_core import *


def inventory():
    groups={}
    for name in plan['arms']:
        n=plan['arms'][name]
        z=unpack(n,'probe')
        assert len(z)==128
        groups[name]=z
    return groups


def N34():
    arms=inventory()
    v={}
    for name,z in arms.items():
        n=plan['arms'][name]
        s=summary(n)['metrics']
        small=prepare_ap(z,True)
        assert abs(ap(small)-s['APS'])<.001
        v[name]=np.asarray([ap(small,j) for j in range(128)])
        emit('jackknife',arm=name,aps=v[name])
    t=[unpack(plan['arms'][k],'states','steps') for k in ['ignore','background']]
    x,y=[arms[k] for k in ['ignore','background']]
    delta=t[0]-t[1]
    dump('history_difference',delta=delta)
    diffs={name:[min(a-v['base']),max(a-v['base']),sum(a<v['base'])] for name,a in v.items()}
    return dict(versusBase=diffs,maxGradientDifference=abs(delta[:,0]).max(),
                changedScores=(x[:,:,0]!=y[:,:,0]).sum(),changedLabels=(x[:,:,1]!=y[:,:,1]).sum(),
                moved=((x[:,:,2:]!=y[:,:,2:]).any(2)).sum(),
                maxAbsJackknifeDifference=abs(v['ignore']-v['background']).max())


def N35():
    arms=inventory()
    v={}
    for name,z in arms.items():
        n=plan['arms'][name]
        s=summary(n)
        a=prepare_ap(z)
        assert abs(ap(a)-s.get('metrics',s)['AP'])<.001
        v[name]=np.array([ap(a,j) for j in range(128)])
        emit('jackknife',arm=name,aps=v[name])
    diffs={name:[min(a-v['base']),max(a-v['base']),sum(a>v['base'])] for name,a in v.items()}
    return diffs


if __name__=='__main__':
    run(globals()[mode])
