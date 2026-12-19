from score import *
from detector import angle

def delta(x,m,valid):
    v=valid.astype(float)
    if m=='temporal':
        x=x-v[:,:,None]*x.sum(axis=1)[:,None,:]/v.sum(axis=1)[:,None,None]
    else:
        x=center(x)
        x=x/np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),1e-80)
    G=x@x.transpose(0,2,1)
    d,U=np.linalg.eigh(G)
    z=U[:,-2:,-2:]*np.sqrt(np.maximum(d[:,None,-2:],0))
    return angle(z[:,0],z[:,1])

def analyze2(f,tag,g,ts,m):
    x=load(f);p=read(f,24)[0]
    masks=[]
    for t in ts:
        idx=np.arange(1,len(t))[:,None]+np.arange(-15,1)
        masks.append(np.where(idx>=0,t[idx.clip(min=0)],-1))
    u,inv=np.unique(np.concatenate(masks),axis=0,return_inverse=True)
    valid=u>=0
    y=delta(np.where(valid[:,:,None],x[u],0.),m,valid)[inv.ravel()]
    j=0
    stats={200:[],240:[]}
    for t in ts:
        r=np.r_[0.,np.cumsum(y[j:j+len(t)-1])]
        j+=len(t)-1
        for end in stats:
            s=t<=end
            ref=p[t[s]]
            drift=max(abs(r[s]-ref))
            err=np.floor(r[s][-1]/(2*np.pi))-np.floor(ref[-1]/(2*np.pi))
            stats[end].append([drift,err])
    for end in stats:
        drift,event=np.array(stats[end]).T
        yield dict(tag=tag,cap=g,end=end,method=m,N=len(drift),maxdrift=max(drift),
                   nslip=sum(drift>=np.pi),nfail=sum(drift>=.25),nwrong=sum(event!=0))
if __name__=='__main__':
    rng=np.random.default_rng(810)
    rows=[]
    for g in [1,5,7]:
        ts=masks(g,rng)
        for m in ['unit','temporal']:
            results=[z for f,tag in files().items()for z in analyze2(f,tag,g,ts,m)]
            rows.extend(results)
            save('extension',rows)
            for end in [200,240]:
                a=[z for z in results if z['end']==end]
                print('cap',g,m,end,*[sum(z[k]for z in a)for k in ['N','nslip','nfail','nwrong']],max(z['maxdrift']for z in a),flush=True)
