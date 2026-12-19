from run import *
import csv
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid
from functools import lru_cache
t=np.arange(161)
def slope(y):return np.polyfit(t[40:],y[40:],1)[0]
@lru_cache(None)
def read(job,n,side):
 D,j,kind,h,dt=job
 a=np.load(path(job))
 z,W=a['z'],a['W']
 region=abs(z-side*D/2)<=30
 p=(abs(W[:,region])**2).sum(axis=2)
 x=(p@z[region])/p.sum(axis=1)
 xs=savgol_filter(x,n,3)
 V=savgol_filter(x,n,3,deriv=1)
 y=np.array([CubicSpline(z,row[:,0])(pt) for row,pt in zip(W,xs)])
 phi=np.unwrap(np.angle(y))
 return xs,V,phi,min(abs(y/y[0])),max(abs(np.diff(phi)))
def score(job,n):
 D,j,kind,h,dt=job
 x,v,phi,amp,jump=read(job,n,-1)
 xr=read(job,n,1)[0]
 rest=read((0,0,'rest',h,dt),n,-1)[2]
 uniform=read((D,0,'uniform',h,dt),n,-1)[2]
 w=slope(rest)
 accel=np.polyfit(t[40:],x[40:],2)[0]*2
 s=A/(xr-x)
 integ=lambda y:cumulative_trapezoid(y,t,initial=0)
 grav=slope(integ(-s))
 kinetic=slope(integ((1-s)*(np.sqrt(1-v*v)-1)))
 obs=slope(phi-rest)/w
 correction=slope(phi-uniform)/w
 return [*job,n,amp,jump,x[-1]-x[0],accel,accel*D*D/A,obs,grav,kinetic,obs-grav-kinetic,correction- (grav+A/D)-kinetic,slope(uniform-rest)/w+A/D,max(abs(v))]
if __name__=='__main__':
 with open('score.csv','w') as f:
    out=csv.writer(f)
    out.writerow('D j kind h dt window amp jump disp a aratio obs grav kin err matched unierr vmax'.split())
    for job in jobs():
        if job[2] not in ('pair','quench') or not Path(path(job)).exists():continue
        if not Path(path((job[0],0,'uniform',*job[-2:]))).exists():continue
        for n in [41,61]:
            row=score(job,n)
            out.writerow(row)
            if n==41:print(*row[:5],*['%.7g'%q for q in row[6:]])
