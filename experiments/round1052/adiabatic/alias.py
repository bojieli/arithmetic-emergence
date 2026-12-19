from extend import *
from family import load,lookup
sys.path.insert(0,'../../round1031/tangent')
from fitrate import record
from scipy.interpolate import CubicSpline
def orbit(q,t):
    r,A,w=load(q)
    a=CubicSpline(np.r_[-r[:3][::-1],r[:4]],np.concatenate([A[:3][::-1],A[:4]]))(0)[:,lookup]
    a[0]-=1
    x=np.zeros((len(t),25,5))+a[0,:,None]
    for j in range(1,5):
        v=(a[2*j-1]+1j*a[2*j])[None,:,None]
        x+=2*(v*np.exp(1j*j*(4*np.pi*np.arange(5)/5-t[:,None,None]*w))).real
    return x.reshape(len(t),125)
def correction(q,w):
    t=np.arange(3585)
    cal=orbit(q,np.arange(3601))
    b=.0031655*360/w*np.sin(np.pi*np.clip((t-1820+w/2)/w,0,1))**6
    B=integ(b,initial=0)
    def shift(sign):
        x=orbit(q,t+sign*B)
        y,H,e=record(cal,x,b*sign,t)
        return np.stack([e,e+.046*H[:,2]],axis=1)*1e6
    i=1820-w//2-380
    x,y=shift(1)[i:],shift(-1)[i:]
    return (x-y)/2,(x+y)/2
for q in ['W','M','P','414']:
    for w in [1440,2880]:
        a,b=correction(q,w)
        v,u=predict(q,w)
        x,y=measured(q,w)
        k=min(len(v),len(x))
        print(q,w,'pred lookup odd/even rms',summary(w,a)[:2],summary(w,b)[:2],'residual',summary(w,x[:k]-v[:k]-u[:k]-a[:k])[:2],summary(w,y[:k]-b[:k])[:2],flush=True)
