import numpy as np,sys,csv
from ticks import *
from pathlib import Path
sys.path.insert(0,'../../round1030/moving')
from apply import record,beta,phase
cases={945:('impulse',720,480,680),947:('reunion',960,880,960),970:('coast',1080,900,1072)}
def load(r,q,name,site):
    folder,N=cases[r][:2]
    a=np.load('../../round'+('863/third'if q=='p' else '860/memory')+'/isolated_'+q+'200_.04_1080_2.npy')[:,site]
    z=np.load(f'../../round{r}/{folder}/{name}_{q}200_.04_{N}_2.npy')[:min(N,1072)+1,site]
    return a,z
def schedule(x,kind,seed):
    N=len(x)-1
    rng=np.random.default_rng(seed)
    if kind in ('phase','wide','cycle'):
        # Same causal threshold scan as generator, using precomputed one-step increments.
        limits={'phase':(.45,2.10),'wide':(1.8,2.65),'cycle':(2*np.pi,2*np.pi)}[kind]
        inc=np.diff(phase(x));a=[0];s=0.;v=rng.uniform(*limits)
        for j,d in enumerate(inc,1):
            s+=d
            if s>=v:
                a.append(j);s=0.;v=rng.uniform(*limits)
        ix=np.array(a)
    elif kind=='random':
        ix=np.r_[0,np.cumsum(rng.integers(1,5,N))]
    elif kind=='alternate':
        ix=np.r_[0,np.cumsum(np.resize([1,7],N))]
    else:ix=np.arange(0,N+1,int(kind))
    return np.r_[ix[ix<N],N]
def batch(a,x,q):
    # Comparison implementation, legacy beta uses all 54 lagged channels.
    u,H,_=record(a,x,np.zeros(len(x)),np.arange(len(x)))
    return np.stack([u,u+.046*H[:,2],u-H[:,:54]@beta['lmp'.index(q)]],axis=1)
def stream(a,x):
    c=Clock(build_table(a))
    return np.array([c.tick(row)for row in x])
def single(r,q,name,site):
    a,x=load(r,q,name,site)
    dense=batch(a,x,q)
    assert np.max(abs(stream(a,x)-dense[:,:2]))<1e-8
    ph=phase(x);t=np.arange(len(x))
    lo,hi=cases[r][2:]
    win=(t>=lo)&(t<=hi)
    ref=(dense-t[:,None])*1e6
    print(r,q,name,site,'mean shift raw/carrier/R1027',ref[win].mean(0).round(3),'end',ref[-1].round(3),'peak',abs(ref).max(0).round(3),flush=True)
    for kind in ['phase','random','wide','alternate','2','4','5','6','7','8','16','17','cycle']:
        for seed in range(1069,1089 if kind in ['phase','random','wide'] else 1070):
            ix=schedule(x,kind,seed)
            if seed==1069 and kind in ['phase','wide']:
                assert np.array_equal(ix,np.unique([*trigger(x,{'phase':(.45,2.10),'wide':(1.8,2.65)}[kind],seed),len(x)-1]))
            h=phase(x[ix])
            winding=np.max(abs(h-ph[ix]))/(2*np.pi)
            sel=win[ix]
            largest=np.max(np.diff(ph[ix]))
            try:
                if np.min(np.diff(h))<=0:raise ValueError("backwards phase")
                out=batch(a,x[ix],q)
            except (ValueError,AssertionError):
                yield [r,q,name,site,kind,seed,-1,len(ix),largest,winding,0,*([np.nan]*10)]
                continue
            if seed==1069 and winding<.5:
                assert np.max(abs(stream(a,x[ix])-out[:,:2]))<1e-8
                L=len(ix)//2
                assert np.max(abs(batch(a,x[ix[:L]],q)-out[:L]))<1e-8
                iso=batch(a,a[ix],q)
                assert np.max(abs(iso-ix[:,None]))<1e-8
            err=(out-dense[ix])*1e6
            for j in range(3):
                e=err[:,j]
                late=e[sel]
                delta=ref[ix[sel],j].mean()-ref[win,j].mean()
                yield [r,q,name,site,kind,seed,j,len(ix),largest,winding,np.diff(out[:,j]).min(),np.mean(e*e)**.5,abs(e).max(),np.mean(late),np.mean(late**2)**.5,e[-1],delta,delta+late.mean(),np.mean(e[ix<=175]**2)**.5,np.mean(e[(ix>=225)&(ix<=375)]**2)**.5,ref[win,j].mean()]
if __name__=='__main__':
    with open('records.csv','w') as f:
        w=csv.writer(f)
        w.writerow('r q name site kind seed method n gap turns minDelta rms peak late lateRms end choice total prior active mean'.split())
        for site in [1,0]:
            for r in cases:
                for name in (['high']if r==970 else ['high','low']):
                    for q in 'lmp':w.writerows(single(r,q,name,site));f.flush()
