import numpy as np,sys
sys.path.insert(0,'../../round866/local')
from assess import get,L,masks,t,write
H0=3.077879396607262
G=.0003
tau=2*np.pi
keys=['.40','.48']
def oriented(z):
    y=z[:,1:].copy()
    y-=y.mean(axis=1,keepdims=True)
    a=y[0]/np.linalg.norm(y[0])
    b=y[1]-a*(a@y[1])
    b/=np.linalg.norm(b)
    q=y@a+1j*(y@b)
    theta=np.r_[0.,np.cumsum(np.angle(q[1:]*q[:-1].conj()))]
    return (z[:,0],theta,q,abs(q)**2/np.sum(y**2,axis=1))
def event(p,v,phi):
    x,th,q,_=p
    if min(np.diff(th))<=0 or th[-1]<phi[-1]:return None
    if v=='angle':return np.interp(phi,th,x)
    # zero of the oriented cross product with a fixed ray
    k=np.searchsorted(th,phi)
    z=q[k-1]*np.exp(-1j*phi);w=q[k]*np.exp(-1j*phi)
    f=-z.imag/(w.imag-z.imag)
    assert np.all((f>=-1e-9)&(f<=1+1e-9)&(((1-f)*z+f*w).real>0))
    return x[k-1]+f*(x[k]-x[k-1])
def poly(phi,x):
    p=phi-phi.mean()
    return np.linalg.lstsq(np.column_stack([np.ones_like(p),p,p*p/2]),x,rcond=None)[0]
def infer(obs,lo,hi,division,kind):
    phi=np.arange(lo*division,hi*division+1)*tau/division
    curves=[event(z,'angle' if kind=='paired' else kind,phi) for z in obs]
    if any(q is None for q in curves):return dict(ok=0,s=np.nan,A=np.nan,H=np.nan,err=np.nan)
    _,s,b=poly(phi,curves[0])
    if kind=='paired':
        (x,u,*_),(y,v,*_),(z,w,*_)=obs
        delta=y-z-(s+b*(u-phi.mean()))*(v-w)
        dx=np.interp(phi,u,delta)
    else:dx=curves[1]-curves[2]
    A=poly(phi,dx)[2]/(2*G)
    return dict(ok=1,s=s,A=A,H=-A-2*s*s,err=-A/(H0+2*s*s)-1)
def tracks(k,rr):
    zz=[]
    for g in ['0','.0003','-.0003']:
        _,b=get(k,g)
        z=L.track(b,t,24)
        q=[oriented(z)]
        for ids in rr:q.append(oriented(L.track(b,ids,24)))
        zz.append((q,[oriented(z[ids]) for ids in rr]))
    return zz
def main():
    rr=[ids for end,rep,ids in masks()if end==240]
    rows=[];track=[]
    for k in keys:
        zz=tracks(k,rr)
        for rep in [-1]+list(range(100)):
            local=[q[rep+1]for q,_ in zz]
            for g,p in zip([0,G,-G],local):
                track.append(dict(k=k,rep=rep,g=g,minPower=min(p[3]),minStep=min(np.diff(p[1])),maxStep=max(np.diff(p[1])),cycles=p[1][-1]/tau))
            modes={'local':local}
            if rep>=0:
                modes['thin']=[r[rep]for _,r in zz]
                modes['independent']=[q[1+(rep+i)%100]for i,(q,_) in enumerate(zz)]
            for mode,obs in modes.items():
                for lo,hi in [(3,9),(2,10)]:
                    for division in [1,4,8]:
                        for kind in ['angle','line','paired']:
                            if mode=='independent' and kind=='paired':continue
                            row=infer(obs,lo,hi,division,kind)
                            rows.append(dict(k=k,rep=rep,mode=mode,lo=lo,division=division,kind=kind,**row))
    write('events.csv',rows);write('tracks.csv',track)
if __name__=='__main__':main()
