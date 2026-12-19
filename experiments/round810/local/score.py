import sys,csv
import numpy as np
from detector import center,sphere,ticks,multiple
sys.path.insert(0,'../../round804/events')
from events import masks,files,read
from envelope import bounds
from functools import lru_cache
@lru_cache(None)
def load(f):
    y=np.loadtxt(f)
    assert y.shape==(241,127)
    return y[:,2:]
methods=['neutralRemoved','plane','affine','raw','chord']
def analyze(f,tag,g,ts):
    x=load(f);p=read(f,24)[0]
    masks=[]
    for t in ts:
        idx=np.arange(1,len(t))[:,None]+np.arange(-7,1)
        masks.append(np.where(idx>=0,t[idx.clip(min=0)],-1))
    u,inv=np.unique(np.concatenate(masks),axis=0,return_inverse=True)
    valid=u>=0
    y=multiple(np.where(valid[:,:,None],x[u],0.),valid)[inv.ravel()]
    s={200:[],240:[]}
    j=0
    for n,t in enumerate(ts):
        r=np.vstack([np.zeros(5),np.cumsum(y[j:j+len(t)-1],axis=0)])
        j+=len(t)-1
        if n==0:
            assert np.max(abs(ticks(x[t])-r))<1e-6
            assert np.max(abs(sphere(x[t])-r[:,0]))<1e-6
        for end in s:
            m=t<=end
            ref=np.tile((p[t[m]]-p[t[0]])[:,None],(1,5))
            ref[1:,-1]-=p[t[1]]-p[t[0]]
            err=r[m]-ref
            event=np.floor(r[m][-1]/(2*np.pi))-np.floor(ref[-1]/(2*np.pi))
            s[end].append(np.stack([np.max(abs(err),axis=0),err[-1],event]))
    for end in s:
        for k,method in enumerate(methods):
            drift,final,event=np.array(s[end])[:,:,k].T
            yield dict(tag=tag,cap=g,end=end,method=method,N=len(drift),
                       maxdrift=max(drift),meddrift=np.median(drift),nslip=sum(drift>=np.pi),nfail=sum(drift>=.25),nwrong=sum(event!=0),
                       meanend=np.mean(final),minend=min(final),maxend=max(final),sdend=np.std(final))
def envelope(f,tag):
    x=load(f)[40:];p=read(f,24)[0][40:]
    for method,a in [('raw',x),('neutralRemoved',center(x))]:
        for g in range(1,11):
            lo,hi=bounds(a,p,g)
            for n in [160,200]:
                count=lambda z:np.floor((p[n]+z[n])/(2*np.pi))-np.floor(p[n]/(2*np.pi))
                yield dict(tag=tag,method=method,cap=g,end=n+40,peak=max(-min(lo[:n+1]),max(hi[:n+1])),mincount=count(lo),maxcount=count(hi))
def save(name,rows):
    with open(name+'.csv','w')as fp:
        w=csv.DictWriter(fp,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
if __name__=='__main__':
    rng=np.random.default_rng(804)
    r=[]
    for g in [5,1,7,10,18]:
        ts=masks(g,rng)
        for f,tag in files().items():
            r.extend(analyze(f,tag,g,ts))
        save('scores',r)
        print('cap',g,flush=True)
    save('bounds',[row for f,tag in files().items()for row in envelope(f,tag)])
