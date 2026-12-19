import sys,json,numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid
from collections import defaultdict
def sm(v):return savgol_filter(v,31,2)
def rate(v):return savgol_filter(v,31,2,deriv=1)
def phi(a,c):return -np.unwrap(np.angle(a[:,c]+1j*a[:,c+1]))
def rms(x,axis=0):return np.sqrt(np.mean(np.square(x),axis=axis))
def compact(a):
    x=a[:,60]/a[:,31]
    r2=a[:,42]/a[:,31]-x*x-(a[:,58]/a[:,31])**2-(a[:,59]/a[:,31])**2
    return (a[-1,66]/a[0,31]>.8 and r2[-1]/r2[0]<2.25 and abs(x).max()<189)
def fit(y):return np.polyfit(np.arange(210,421),y[210:],1)[0]
def analyze(a,b,m,col):
    t=a[:,0];x=a[:,60]/a[:,31]
    dt=np.sqrt(1-np.diff(sm(x))**2)
    tau=np.r_[0,np.cumsum(dt)]
    g=1/np.gradient(tau)
    at=lambda y:CubicSpline(t,y)(tau)
    s=sm(a[:,75]);s0=at(sm(b[:,75]))
    D=sm(a[:,73]**2+a[:,74]**2);D0=at(sm(b[:,73]**2+b[:,74]**2))
    assert np.min(D)>0 and np.min(D0)>0
    z=phi(a,col);z0=phi(b,col)
    U=m*(s-s0)
    K=at(rate(phi(b,73)))-m*(1+s0)
    ratios=[D/D0,D/D0*(2/(1+g))**2,D/D0*(1+s)/(1+s0)*((2+s0)/(1+g*(1+s)))**2]
    H=np.array([0*U,U]+[U+K*(r**(2/3)-1) for r in ratios])
    corr=cumulative_trapezoid(H,tau,initial=0)
    y=z-at(z0)
    err=(y-corr)/fit(z0)
    return fit(err.T),rms(np.array([rate(e)[210:406] for e in err]),1)
summary=defaultdict(list)
np.set_printoptions(precision=6,suppress=True)
for i,folder in enumerate(sys.argv[1:],1):
 d=Path(folder)
 m=np.fromfile(d/'profile20.bin',dtype='d',count=1)[0]
 for p in sorted(d.glob('t*.json')):
    j=json.loads(p.read_text())
    if j['target']==0:continue
    a=np.loadtxt(p.with_suffix('.dat'));b=np.loadtxt(d/(p.stem.rsplit('_',2)[0]+'_0_0.dat'))
    if abs(fit(a[:,60]/a[:,31])-j['target'])>=.00002:continue
    _,amp,dt,_,_=p.stem.split('_')
    good=compact(a) and compact(b)
    for col in (73,69,71):
        e,h=analyze(a,b,m,col)
        if col==73:print(p.stem,'compact',good,'bias',e,'rateRMS',h)
        summary[(dt,'known' if amp in ('10','12') else 'new',col)].append((e,h,good))
for key,v in sorted(summary.items()):
 e,h,good=zip(*v); e=np.array(e);h=np.array(h)
 print('group',key,len(v),'durable',sum(good),'rms',rms(e),'rateRMS',rms(h),'wins',np.sum(abs(e)<abs(e[:,:1]),axis=0))
 if any(good):print('durable only',rms(e[list(good)]))
