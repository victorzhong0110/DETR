from resolution_dev import *

def M20R():
    views=np.concatenate([unpack(93,'views'+str(k)) for k in range(4)])
    ref=unpack(92,'orig');by={}
    for n in [129,130,131,132,133]:
        rows=[];zlist=[];discord=0;winners=[]
        for i,e in enumerate(events(n,'choice')):
            r,a=dev()[i];b,y,area=objects(i);large=set(np.flatnonzero(area>=9216))
            p=views[i,e['views']].reshape(-1,6);z=p[e['kept']];zlist.append(z)
            # Mimic torchvision batched_nms in float32. Never replace recorded final indices.
            boxes=p[:,2:]+max(r['width'],r['height'])
            boxes=boxes+p[:,1,None]*(boxes.max()+np.float32(1))
            q=np.c_[p[:,:2],boxes]
            raw=nms(p);kept=nms(q);ok=kept[:100]==e['kept']
            discord+=int(not ok)
            emit('kept',step=i,arm=n,same=ok,rawSame=raw[:100]==e['kept'],reconstructed=kept)
            v=[]
            for t in [.5,.75]:
                f,l,pre,last=[set(pairs(u,i,t)) for u in [ref[i],p[:100],p,z]]
                v.extend([len(l),len(pre),len(last),len(last-l),len(l-last),len((l-last)&large),len((f-pre)&large),len(f&large),len(last&large),len((f&pre)-last & large)])
                if ok:
                    mid=set(pairs(p[kept],i,t))
                    winners.append([t,len(((f&pre)-mid)&large),len(((f&mid)-last)&large)])
            old=set(pairs(p[:100],i));new=set(pairs(z,i))-old
            strict=set(pairs(z,i,.75));_,dup=assign(z,i)
            c=[len(new-strict),sum(z[j,0]>=.5 for j in dup)]
            emit('merge',arm=n,step=i,counts=v,extras=c,selected=e['views'])
            rows.append([*v,*c])
        counts=total(rows);assert counts[2]==summary(n)['hits']
        by[str(n)]=dict(at50=counts[:10],at75=counts[10:20],newLoose_highDup=counts[20:],discord=discord,
                        nms_cap75=total([x[1:] for x in winners if x[0]==.75]),apnc=score(zlist,None))
    return by
if __name__=='__main__':run(M20R)
