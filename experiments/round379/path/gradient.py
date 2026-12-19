import numpy as np,json,sys
from pathlib import Path
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
def phase(q,c):
    y=-np.unwrap(np.angle(q[:,c]+1j*q[:,c+1]))
    return y
def smooth(x):return savgol_filter(x,31,2)
def rms(x):return np.sqrt(np.mean(x*x))
for d in sys.argv[1:]:
 for p in sorted(Path(d).glob('t*.triple')):
    if '_0_0.' in str(p):continue
    q=np.loadtxt(p)
    base=np.loadtxt(p.with_name(p.stem.rsplit('_',2)[0]+'_0_0.dat'))
    t=q[:,0]
    k0=json.loads(p.with_suffix('.json').read_text())['k']
    x,y,z=q[:,60]/q[:,31],q[:,63]/q[:,11],q[:,62]/(q[:,31]+2*q[:,32])
    mask=(t>=225)&(t<=405)&(abs(x-y)>=.1)
    X=smooth(x)
    tau=np.r_[0,np.cumsum(np.sqrt(1-np.diff(X)**2))]
    print(p.stem,'valid',mask.sum())
    if not mask.any():continue
    for c in [69,71,73]:
        a,b,h=[phase(q,c+17*i) for i in range(3)]
        k=(b-a)[mask]/(x-y)[mask]
        dx=(x-z)[mask];true=(h-a)[mask]
        v=np.gradient(X)[mask]
        omega=np.gradient(smooth(a))[mask]+k*v
        ref=CubicSpline(t,np.gradient(smooth(phase(base,c))))(tau[mask])
        print(c,'k0, k mean,std',k0,k.mean(),k.std(),'RMS phase zero launch inferred',rms(true),rms(true-k0*dx),rms(true-k*dx))
        print('speed mismatch mean,rms',np.mean(k/omega-v),rms(k/omega-v),'non timelike',np.sum(omega<=abs(k)))
        if np.all(omega>abs(k)):
            e=np.sqrt(omega**2-k**2)/ref-1
            print('mass residual mean,rms',e.mean(),rms(e))
