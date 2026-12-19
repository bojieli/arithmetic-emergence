from analyze import *
from slip import kpath
for r,path in enumerate(sys.argv[1:],1):
 d=Path(path);m=np.fromfile(d/'profile20.bin',dtype='d',count=1)[0]
 for amp in (12,10):
    p=d/f't{r}_{amp}_250_31_3.bin';b=d/f't{r}_{amp}_250_0_0.bin'
    if not p.exists():continue
    a=read(p,r,m);ref=read(b,r,m)
    def clocks(x,p):
        v=sm(x[0],1);k=kpath(p,r,m,x[0])
        u=model(x,m,0,4)
        drift=(np.sqrt(u*u+k*k)-v*k)/np.sqrt(1-v*v)
        return np.stack([u,drift])
    tau=np.r_[0,np.cumsum(np.sqrt(1-np.diff(sm(a[0]))**2))]
    at=lambda y:CubicSpline(np.arange(421),y,axis=-1)(tau)
    y=a[2]-at(ref[2])
    cumul=cumulative_trapezoid(clocks(a,p)-at(clocks(ref,b)),tau,initial=0)
    z=np.vstack([y,y-cumul])/fit(ref[2])
    print(p.stem,'baseline, curvature, with slip')
    for i,j in [(0,105),(105,210),(210,315),(315,420),(210,420)]:
        print(i,j,np.polyfit(np.arange(i,j+1),z[:,i:j+1].T,1)[0])
    print('rate rms',np.sqrt(np.mean(sm(z.T,1)[210:406]**2,axis=0)))
    print("shortened rate rms",np.sqrt(np.mean(sm(z.T,1)[210:390]**2,axis=0)))
