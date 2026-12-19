from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline,PchipInterpolator
from scipy.integrate import cumulative_trapezoid as integrate
m=np.sqrt((1-np.cos(2*np.pi/5))/4)
train=['symm','amp2','iso2','ax2']
test=['tm','tmatch','iso3','ax3']
def raw(k):
    root=Path('../../round1107/strain/compact' if k in ('amp2','iso2','ax2','iso3','ax3') else '../../round1103/moving/compact')
    d=np.load(root/(k+'.npz'));x=d['nominal']
    return float(d['params'][3]),x[:,0]+1j*x[:,1],1+x[:,4]
def make(name,ref=None):
    v,q,r=raw(name)
    w,qr,rr=raw(ref or ('symr' if name in train else 'tr'))
    t=np.arange(8001)
    s=t[2000:]*np.sqrt(1-v*v)
    p=-np.unwrap(np.angle(q));p-=p[0]
    pr=-np.unwrap(np.angle(qr));pr-=pr[0]
    interp=lambda a:CubicSpline(t,a)(s)
    def features(a,b):
        assert min(1-b)>0
        return np.c_[b,a*a,a,a*a/(1-b)]
    X=features(abs(q[2000:]),r[2000:])-features(interp(abs(qr)),interp(rr))
    F=(p[2000:]-interp(pr))/m
    A=PchipInterpolator(pr,t)(p[2000:])-s
    return s,np.c_[F,integrate(X,s,initial=0,axis=0),A],X
def block(s,data,k=100):return np.diff(data[::k],axis=0)/np.diff(s[::k])[:,None]
def fit(dataset):
    # Phase discrepancy, scalar mean, |q|², |q|, |q|²/(1-r), inverse benchmark
    out={'raw':[1,0,0,0,0,0],'inverse':[0,0,0,0,0,1],'scalar':[1,-1,0,0,0,0],'gauss':[1,-1,0,0,-1.5,0]}
    z=np.vstack([block(s,d) for s,d,x in dataset])
    for label,idx in [('power',[1,2]),('norm',[1,3]),('pressure',[1,4])]:
        b=np.linalg.lstsq(z[:,idx],z[:,0],rcond=None)[0]
        v=np.zeros(6);v[0]=1;v[idx]=-b
        out[label]=v
        print(label,'coefficients',*b,'normalized condition',np.linalg.cond(z[:,idx]/np.linalg.norm(z[:,idx],axis=0)))
    return out
def measure(s,F):
    step=int(np.ceil(1000/(s[1]-s[0])))
    n=len(s)
    def maxslope(y):
        lo=0;hi=np.max(abs(np.diff(y)))/(s[1]-s[0])
        for _ in range(42):
            mid=(lo+hi)/2;z=y-s*mid
            if np.max(z[step:]-np.minimum.accumulate(z[:-step]))>0:lo=mid
            else:hi=mid
        return hi
    return 1e6*np.r_[(F[-1]-F[0])/(s[-1]-s[0]),max(maxslope(F),maxslope(-F)),*[np.sqrt(np.mean((np.diff(F[::k])/np.diff(s[::k]))**2)) for k in [1,100]]]
def report(name,case,betas):
    s,D,X=case
    print(name,'rms feature diffs',np.sqrt(np.mean(X**2,axis=0)))
    for label,b in betas.items():
        print(name,label,*np.round(measure(s,D@b),3))
if __name__=='__main__':
    betas=fit([make(n)for n in train])
    print('case model whole worst1000 RMS1 RMS100 ppm')
    for name in train+test:report(name,make(name),betas)
