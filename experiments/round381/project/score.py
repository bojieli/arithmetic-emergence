import numpy as np,sys,json
from pathlib import Path
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
def rate(y):return np.polyfit(np.arange(210,421),y[210:],1)[0]
def phase(d,c):return -np.unwrap(np.angle(d[:,c]+1j*d[:,c+1]))
def props(a):
 x=a[:,60]/a[:,31];r2=a[:,42]/a[:,31]-x*x-(a[:,58]/a[:,31])**2-(a[:,59]/a[:,31])**2
 q=a[:,33]; u=a[:,34]; E=a[:,11];loss=a[:,12]
 return dict(crossings=max(a[:,27]),upper=max(a[:,28]),coreEnergy=a[-1,68]/E[0],minS=min(a[:,75]),core=a[-1,66]/a[0,31],width=np.sqrt(r2[-1]/r2[0]),margin=189-max(abs(x)),peakB=max(a[:,32])/a[0,31],balance=max(abs((E+loss)/E[0]-1)),loss=loss[-1]/E[0],charge=max(abs(q/q[0]-1)),weighted=max(abs((q+2*u)/q[0]-1)),v=rate(x))
def history(a,b,c=69):
 x=a[:,60]/a[:,31];tau=np.r_[0,np.cumsum(np.sqrt(1-np.diff(savgol_filter(x,31,2))**2))]
 z=phase(b,c)
 return rate(phase(a,c)-CubicSpline(a[:,0],z)(tau))/rate(z)
def text(row):return ' '.join('%s=%.8g'%(key,v) for key,v in row.items())
def good(z):return z['core']>.8 and z['width']<1.5 and z['margin']>0
out={}
for r,dd in enumerate(sys.argv[1:3],1):
 d=Path(dd)
 for c,amp in [(10,12),(10,10),(5,12),(0,12),(0,10)]:
    n=f'r{r}_c{c}_a{amp}'
    if c==0:
        paths=[Path(sys.argv[r+2])/f't{r}_{amp}_250_{i}.dat' for i in ['0_0','31_3']]
    else:
        paths=[d/(n+'_rest.dat'),*sorted(d.glob(n+'_[0-5].dat'))]
    if not paths[0].exists():continue
    b=np.loadtxt(paths[0]);br=props(b);print(n,'rest',text(br))
    for p in paths[1:]:
        a=np.loadtxt(p)
        row=props(a)
        if abs(row['v']-.31)>=.00002:
            print(n,p.stem,'search',row['v']);continue
        res=history(a,b);durable=good(br) and good(row)
        print(n,p.stem,'matched',text(row),'history',res,'point',history(a,b,73),'both compact',durable)
        out[r,c,amp]=res,durable
for r,c,a in sorted(out):
 if r==1 and (2,c,a) in out:
    x,u=out[1,c,a];y,v=out[2,c,a]
    print('c amp spread joint pass',c/10,a/10,abs(x-y),bool(u and v and max(abs(x-y),abs(x),abs(y))<.001))
