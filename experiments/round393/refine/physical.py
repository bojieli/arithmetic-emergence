from pathlib import Path
import json,sys,numpy as np
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
t=np.arange(421)
def rate(x):return np.polyfit(t[210:],x[210:],1)[0]
def read(p):
 rec=json.loads(p.read_text())
 z=np.loadtxt(p.with_suffix('.dat'))
 assert z.shape==(421,82) and np.isfinite(z).all() and np.array_equal(t,z[:,0])
 return rec['args'],z
def metrics(z):
 E=z[:,11];A=z[:,31];x=z[:,63]/E
 width=np.sqrt(z[:,42]/A-((z[:,58:61]/A[:,None])**2).sum(1))
 return [E[0],rate(x),max(abs(np.diff(x))),z[-1,68]/E[0],width[-1]/width[0],max(abs((E+z[:,12])/E[0]-1)),min(z[:,75]),max(z[:,32])/A[0]]
def compact(m):return m[2]<1 and m[3]>.8 and m[4]<1.5
def history(z,b):
 x=z[:,63]/z[:,11]
 residuals=[]
 for w in [31,15,61]:
    v=np.diff(savgol_filter(x,w,2))
    if max(abs(v))>=1:return None
    tau=np.r_[0,np.cumsum(np.sqrt(1-v*v))]
    for col in [69,71,73]:
        phase=[]
        for a in [z,b]:
            u=a[:,col]+1j*a[:,col+1]
            phi=-np.unwrap(np.angle(u))
            if min(abs(u))<1e-6*abs(u[0]) or max(abs(np.diff(phi)))>=3:return None
            phase.append(phi)
        mov,rest=phase
        err=mov-CubicSpline(t,rest)(tau)
        residuals.append(rate(err)/rate(rest))
 return [residuals[0],min(residuals),max(residuals)]
print('path E0 v maxStep core width maxBalance minS peakB status primary min9 max9')
for arg in sys.argv[1:]:
 for p in sorted(Path(arg).glob('*.json')):
    args,z=read(p)
    mz=metrics(z);mz[0]*=(540/args[0])**3
    hist=[]
    if args[12]==0:status='rest'
    else:
        if '_v' in p.stem:rest=p.stem.split('_v')[0]+'_v0_0'
        else:rest=p.stem.split('_k')[0]+'_k0'
        bargs,b=read(p.with_name(rest+'.json'))
        assert bargs[:12]+bargs[13:]==args[:12]+args[13:] and bargs[12]==0
        h=history(z,b)
        if not compact(mz) or not compact(metrics(b)):status='unstable'
        elif h is None:status='unreadable'
        else:status='usable';hist=h
    print(p.parent.name+'/'+p.stem,*('%.9g'%v for v in mz),status,*('%.9g'%v for v in hist))
