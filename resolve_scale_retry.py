"""M12: isolate the two top-left coordinates when computing area."""
from resolution_dev import *
def M12():
    v=[]
    for i,(r,a) in enumerate(dev()):
        z=dec(layers(i)[-1],r);b,y,_=objects(i)
        m=events(14)[i]['matches']['same0.5']
        j=np.array(list(map(int,m)),int);s=np.array(list(m.values()),int)
        wh=b[:,2:]-b[:,:2];delta=np.c_[-wh,wh]*.025;grow=b+delta;shrink=b-delta
        scale=np.array([r['width'],r['height']]*2)
        keep=np.all((grow>=0)&(grow<=scale),1)[j]
        adj=[ious(z[s,2:4],a[j]).diagonal()[keep] for a in [grow,shrink]]
        ratios=(z[s,4:]-z[s,2:4])[keep].prod(1)/wh[j][keep].prod(1)
        sums=[sum(keep),sum(adj[0]-adj[1]),sum(ratios>1)]
        for t in np.linspace(.5,.95,10):sums.append(int(sum(adj[0]>=t))-int(sum(adj[1]>=t)))
        emit('locked',step=i,sizes=ratios,perTargetIoU=adj,sums=sums)
        v.append(sums)
    b=boot(v)
    return dict(totals=total(v),growMinusShrink95=ci(b[:,1]/b[:,0]),larger95=ci(b[:,2]/b[:,0]))

if __name__=='__main__':run(M12)
