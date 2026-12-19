from longrun import *
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid
from functools import lru_cache
import csv
t=np.arange(321)
def slope(y):return np.polyfit(t[140:],y[140:],1)[0]
@lru_cache(None)
def load(job):
 a=np.load(path(job))
 return a['W'],a['z']
@lru_cache(None)
def read(job,w,side):
 W,z=load(job)
 x0=job[0]*side/2
 p=(abs(W)**2).sum(axis=2)
 x=np.full(len(t),x0)
 # Integrals on moving apertures by interpolating cumulative moments
 def cumulative(y):
    return CubicSpline(z,cumulative_trapezoid(y,z,axis=1,initial=0),axis=1)
 a=cumulative(p)
 b=cumulative(p*z)
 def diff(f,x):return np.diag(f(x+abs(w))-f(x-abs(w)))
 for _ in range(1 if w>0 else 5):x=diff(b,x)/diff(a,x)
 X=savgol_filter(x,41,3)
 V=savgol_filter(x,41,3,deriv=1)
 y=CubicSpline(z,W[:,:,0],axis=1)(X).diagonal()
 return X,V,np.unwrap(np.angle(y)),min(abs(y/y[0])),max(abs(np.diff(np.unwrap(np.angle(y)))))
def score(job,W):
 D,j,kind,h,dt=job
 x,v,phi,amp,jump=read(job,W,-1)
 xr=read(job,W,1)[0]
 rest=read((0,0,'rest',h,dt),W,-1)[2]
 uniform=read((D,0,'uniform',h,dt),W,-1)[2]
 w=slope(rest)
 accel=np.polyfit(t[140:],x[140:],2)[0]*2
 s=A/(xr-x)
 integ=lambda y:cumulative_trapezoid(y,t,initial=0)
 grav=slope(integ(-s))
 kinetic=slope(integ((1-s)*(np.sqrt(1-v*v)-1)))
 obs=slope(phi-rest)/w
 correction=slope(phi-uniform)/w
 expected=slope(integ(A/(xr-x)**2))
 return [*job,W,amp,jump,x[-1]-x[0],accel,accel/expected,obs,grav,kinetic,obs-grav-kinetic,correction-(grav+A/D)-kinetic,slope(uniform-rest)/w+A/D,max(abs(v))]
if __name__=='__main__':
 with open('longscore.csv','w') as f:
    out=csv.writer(f)
    out.writerow('D j kind h dt aperture amp jump disp a aratio obs grav kin err matched unierr vmax'.split())
    for job in jobs():
        if job[2] not in ('pair','quench') or not Path(path(job)).exists():continue
        if not Path(path((job[0],0,'uniform',*job[-2:]))).exists():continue
        for width in [25,30,40,50,-30]:
            row=score(job,width)
            out.writerow(row)
            print(*row[:6],*['%.6g'%q for q in row[8:]])
