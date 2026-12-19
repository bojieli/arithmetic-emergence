from assess import *
from pathlib import Path
def fit(x,y,u):
    tr=(u>=10000)&(u<20000)
    ts=(u>=20000)&(u<30000)
    slope,inter=np.polyfit(x[tr],y[tr],1)
    def quality(m):return 1-np.mean((x[m]*slope+inter-y[m])**2)/np.var(y[m])
    return [slope,quality(tr),quality(ts)]
for f in sorted(Path('data').glob('*.npz')):
    y=np.load(f)['y']
    t,q=y.T[:2]
    u,a=ticks(t,q)
    i=np.arange(0,len(u)-6,6)
    start,end=u[i],u[i+6]
    ok=((start>=10000)&(end<20000))|((start>=20000)&(end<30000))
    w=12*np.pi/(end-start)
    def ave(z,x,b,c):
        s=np.r_[0,np.cumsum(x)]
        m=np.searchsorted(z,b)
        n=np.searchsorted(z,c)
        return (s[n]-s[m])/(n-m)
    width=ave(t,y[:,7],start,end)
    strength=np.log(ave(u[:-1],a,start,end))
    print(f.stem,*['%.6g'%a for x in [width,strength] for a in fit(x[ok],w[ok],start[ok])])
