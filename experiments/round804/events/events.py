import sys, csv
from pathlib import Path
import numpy as np
sys.path.insert(0,'../../round796/causal')
from run import pairs,read,traces
methods=['sphere','plane','ellipse']
def angle(a,b):
    # any batch, return the principal angle, invariant to positive rescaling
    A=np.linalg.norm(a,axis=-1);B=np.linalg.norm(b,axis=-1)
    assert np.min(A)>0 and np.min(B)>0
    return np.arccos(np.clip((a*b).sum(axis=-1)/(A*B),-1,1))
def steps(blocks):
    # rows left padded with zeroes as needed, last two always real
    a=angle(blocks[:,-2],blocks[:,-1])
    u,s,_=np.linalg.svd(blocks,full_matrices=False)
    z=u[:,:,:2]*s[:,None,:2]
    b=angle(z[:,-2],z[:,-1])
    x,y=z.transpose(2,0,1)
    design=np.stack([x*x,2*x*y,y*y],axis=-1)
    co=np.linalg.pinv(design,rcond=1e-5).sum(axis=-1)
    E=co[:,[0,1,1,2]].reshape(-1,2,2)
    d,V=np.linalg.eigh(E)
    ok=(d[:,0]>0)&(d[:,1]<100*d[:,0])&((blocks**2).sum(axis=-1)>0).all(axis=-1)
    z[ok]=(z[ok]@V[ok])*np.sqrt(d[ok,None,:])
    e=angle(z[:,-2],z[:,-1])
    return np.column_stack([a,b,e])
def ticks(z):
    # no access to any record outside the current and prior 7 observations
    idx=np.arange(1,len(z))[:,None]+np.arange(-7,1)
    blocks=np.where((idx>=0)[:,:,None],z[np.maximum(0,idx)],0.)
    return np.vstack([np.zeros(3),np.cumsum(steps(blocks),axis=0)])
def controls():
    t=np.arange(70)
    for name,w in [('direct',.6*t),('reverse',-.6*t),('backtrack',.6*abs(t-35)),('aliased',(.6+2*np.pi)*t)]:
        z=np.column_stack([np.cos(w),np.sin(w)])
        r=ticks(z)
        assert np.max(abs(r-.6*t[:,None]))<1e-6
        print(name,'signed advance',w[-1]-w[0],'readings',r[-1])
    y=np.column_stack([np.cos(.6*t),.5*np.sin(.6*t)])
    r=ticks(y)
    print('ellipse drift',np.max(abs(r-.6*t[:,None]),axis=0))
def files():
    used={}
    for tag,a,b,_ in pairs():
        for k,f in [(tag,a),(tag.replace('boost','')+'Rest',b)]:
            if f not in used:used[f]=k
    for f in sorted(Path('../../round798/transfer').glob('*/*.txt')):
        name=f.parent.name+'04'+f.stem.split('_')[0]+f.stem.split('_')[1]
        used[str(f)]=name
    assert len(used)==len(set(used.values()))==36
    return used
def masks(g,rng):
    out=[]
    for _ in range(100 if g>1 else 1):
        t=[40]
        for end in [200,240]:
            while t[-1]<end:t.append(min(t[-1]+rng.integers(1,g+1),end))
        out.append(np.array(t))
    return out
def analyze(f,tag,g,ts):
    z,_,_,raw=traces(f)
    p=read(f,24)[0]
    # Vectorize over observations, deduplicate identical trailing windows.
    blocks=[]
    for t in ts:
        idx=np.arange(1,len(t))[:,None]+np.arange(-7,1)
        blocks.append(np.where(idx>=0,t[np.maximum(0,idx)],-1))
    blocks=np.concatenate(blocks)
    u,inv=np.unique(blocks,axis=0,return_inverse=True)
    vals=steps(np.where((u>=0)[:,:,None],z[u],0.))[inv.ravel()]
    j=0;stats={200:[],240:[]}
    for n,t in enumerate(ts):
        r=np.vstack([np.zeros(3),np.cumsum(vals[j:j+len(t)-1],axis=0)])
        if not n:assert np.max(abs(r-ticks(z[t])))<1e-6
        j+=len(t)-1
        for end in stats:
            l=t<=end
            ref=p[t[l]]-p[40]
            err=r[l]-ref[:,None]
            drift=np.max(abs(err),axis=0)
            event=np.floor(r[l][-1]/(2*np.pi))-np.floor(ref[-1]/(2*np.pi))
            stats[end].append(np.stack([drift,err[-1],event,r[l][-1]]))
    for end in stats:
        data=np.array(stats[end])
        for i,m in enumerate(methods):
            drift,final,event,counter=data[:,:,i].T
            yield dict(tag=tag,cap=g,end=end,method=m,N=len(drift),ref=p[end],raw=raw[end]-raw[40]-p[end],
                       maxdrift=max(drift),meddrift=np.median(drift),p95=np.quantile(drift,.95),
                       nslip=sum(drift>=np.pi),nfail=sum(drift>=.25),nwrong=sum(event!=0),
                       meanend=np.mean(final),minend=min(final),maxend=max(final),sdend=np.std(final),countermean=np.mean(counter))
if __name__=='__main__':
    controls()
    rng=np.random.default_rng(804)
    rows=[]
    for g in (5,1,7,10,18):
        ts=masks(g,rng)
        for f,tag in files().items():rows.extend(analyze(f,tag,g,ts))
        print('cap',g,flush=True)
        with open('events.csv','w') as fp:
            w=csv.DictWriter(fp,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
