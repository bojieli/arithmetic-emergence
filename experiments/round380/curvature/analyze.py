from pathlib import Path
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
import numpy as np,sys
def sm(x,n=0):return savgol_filter(x,31,2,deriv=n,axis=0)
def fit(y):return np.polyfit(np.arange(210,421),y[210:],1)[0]
def read(p,r,m):
    q=np.loadtxt(p.with_suffix('.dat'))
    assert np.array_equal(q,np.loadtxt(p.with_suffix('.replay')))
    raw=np.fromfile(p,'<f4').reshape(421,9,27,5,2).astype(float)
    x=q[:,60]/q[:,31]
    f=x-np.rint(x)
    # Linear interpolation, matching the point readout in the previous experiment
    C=np.exp(-2j*np.pi*np.arange(5)*r/5)/5
    field=raw[...,0]+1j*raw[...,1]/m
    def interp(u,j=0):
        a=u[:,:,13+j];b=u[np.arange(len(x)),:,13+j+np.sign(f).astype(int)]
        return a+(b-a)*abs(f[:,None])
    S=interp(raw[...,0].mean(axis=-1))[:,0]
    assert np.max(abs(S-q[:,75]))<1e-8
    z=interp(field@C)[:,0]*m
    assert np.max(abs(z-(q[:,73]+1j*q[:,74])))<1e-8
    print('verified',p.stem,'max signal mismatch',max(abs(z-(q[:,73]+1j*q[:,74]))))
    return x,sm(S),-np.unwrap(np.angle(z)),[lambda j,u=u:interp(u,j) for u in [abs(field@C),abs(raw[...,0]@C)]]
def model(data,m,mode,order):
    x,s,phi,sections=data
    R=sections[mode]
    A=R(0);z=A[:,0]
    def deriv(a,b,c,d):
        if order==2:return (b-2*z+c)/25
        return (-a+16*b-30*z+16*c-d)/300
    xx=deriv(*A[:,1:5].T);yy=deriv(*A[:,5:9].T)
    a,b,c,d=[R(j)[:,0] for j in (-10,-5,5,10)]
    ww=deriv(a,b,c,d)
    w=(a-8*b+8*c-d)/60 if order==4 else (c-b)/10
    v=sm(x,1);acc=sm(x,2)
    wave=(sm(z,2)-2*v*sm(w,1)-acc*sm(w)-(1-v*v)*sm(ww)-sm(xx+yy))/sm(z)
    S=m*(1+s)
    assert min(S*S+wave)>0
    return np.sqrt(S*S+wave)
def compare(p,b,r,m):
    a=read(p,r,m);ref=read(b,r,m)
    t=np.arange(421)
    tau=np.r_[0,np.cumsum(np.sqrt(1-np.diff(sm(a[0]))**2))]
    at=lambda y:CubicSpline(t,y)(tau)
    diff=a[2]-at(ref[2])
    def score(y):
        e=(diff-cumulative_trapezoid(y,tau,initial=0))/fit(ref[2])
        return fit(e),np.sqrt(np.mean(sm(e,1)[210:406]**2))
    print(p.stem,'error and rate rms baseline / scalar',score(t*0),score(m*(a[1]-at(ref[1]))))
    for mode in [0,1]:
        for order in [4,2]:
            y=model(a,m,mode,order)-at(model(ref,m,mode,order))
            print('mode order',mode,order,'err,rms',score(y))
if __name__=="__main__":
    for r,path in enumerate(sys.argv[1:],1):
        d=Path(path); m=np.fromfile(d/'profile20.bin',dtype='d',count=1)[0]
        for amp in [12,10]:
            p=d/f't{r}_{amp}_250_31_3.bin'
            if p.exists():compare(p,d/f't{r}_{amp}_250_0_0.bin',r,m)
