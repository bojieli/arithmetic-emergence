import sys,numpy as np
sys.path.insert(0,'../../round1039/adiabatic')
from contour import compute
from scipy.integrate import cumulative_trapezoid as integ
from pathlib import Path
def pulse(w):
    t=np.arange(w+720);b=(.0031655*360/w)*np.sin(np.pi*np.clip((t-380)/w,0,1))**6
    assert abs(np.trapezoid(b)-.35611875)<1e-12
    return t,b
def evaluate(w,d,cut=65):
    t,b=pulse(w)
    h=np.exp(-float(d['eta'])*t)
    n=int(d['n']);f=d['fr'][:cut,:2]
    x=np.fft.irfft(f.conj().T*np.fft.rfft(h*b,n)[:len(f)],n)[:,:len(t)]/h
    H,E=integ(x,initial=0,axis=1)*1e6
    return np.stack([E,E+.046*H],axis=1)
def summary(w,V):
    a=V[380:381+w]
    return np.r_[np.mean(a*a,0)**.5,V[380+w+209:380+w+290].mean(0),V[380+w//2],np.abs(a).max(0)]
def freq(q,n,eta):
    f=Path(f'freq_{q}_{n}_{eta}.npz')
    if not f.exists():compute(q,n,eta,64)
    return np.load(f)
def make(q):
    with open('forecast_'+q+'.txt','w')as out:
        for n,eta in [(12800,.00065),(25600,.000325)]:
            d=freq(q,n,eta)
            for w in [1440*n//12800,2880*n//12800]:
                v=evaluate(w,d)
                print(q,w,*summary(w,v),np.max(abs(v-evaluate(w,d,49)),axis=0),file=out,flush=True)
if __name__=='__main__':
    for q in sys.argv[1:]:make(q)
