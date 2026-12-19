from validate922 import *
from scipy.interpolate import CubicSpline
def fwd(z):
    return np.r_[0.,np.cumsum(np.angle(z[1:]*z[:-1].conj())%(2*np.pi))]
@lru_cache(None)
def spline(name,k):
    z=base(k)if name=='iso' else zeta(raw(name,k)[0][:,0])
    return CubicSpline(t,z)
def stream(u,k,frac=False):
    z=spline('iso','l')(u)
    x=spline('iso','m')(u)
    q='l' if k<2 else 'm'
    b=[spline(name,q)(u) for name in ([0]if k%2==0 else range(1,5))]
    return z,fwd(z),fwd(x),np.array([fwd(y)for y in b])
def get(ids):
    p=merge([stream(u,k)for k,u in enumerate(ids)])
    if p is None:return None
    z,l=solve(*p)
    return z,l
def main():
    f,r=data();targets=contrast(slopes(t,f[:,1])),contrast(slopes(t,r));rng=np.random.default_rng(924)
    rows=[]
    for name in ['swap','drop','open','mixed','perm','20','35','fraction','fdrop']:
        for j in range(100):
            if name=='perm':
                h=rng.permuted(t[1:].reshape(-1,4),axis=1)
                ids=[np.r_[0,x]for x in h.T]
            elif name in ['20','35']:
                u=t[1:][rng.random(720)>float(name)/100]
                ids=[np.r_[0,x]for x in u[:len(u)//4*4].reshape(-1,4).T]
            elif name in ['fraction','fdrop']:
                ids=schedules('swap' if name=='fraction' else 'drop',rng,j)
                # random disjoint subframe offsets, smooth interpolated sensor
                ids=[np.r_[0,x[1:]-rng.uniform(.05,.95,len(x)-1)]for x in ids]
            else:ids=schedules(name,rng,j)
            try:p=get(ids)
            except (AssertionError,np.linalg.LinAlgError):p=None
            gap=max(max(np.diff(q)) for q in ids)
            score={x+y:(0 if y=='OK' else np.nan)for x in ['time','phase']for y in ['','R','OK','R36']}
            if p is not None:
                z,l=p
                score=scores(z,[l],ids[0][:len(l)],targets)
            rows.append(dict(name=name,j=j,gap=gap,**score))
        sub=rows[-100:]
        print(name,'valid',sum(np.isfinite(q['phase'])for q in sub),'passes time and phase',sum(q['timeOK']for q in sub),sum(q['phaseOK']for q in sub),'median err',np.nanmedian([q['phase']for q in sub]),'max gap',max(q['gap']for q in sub),flush=True)
    store('winding.csv',rows)
if __name__=='__main__':main()
