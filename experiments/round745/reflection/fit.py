import numpy as np
from scipy.ndimage import map_coordinates,spline_filter
from scipy.optimize import least_squares
from scipy.interpolate import make_interp_spline, PchipInterpolator
dt=1.024;dx=.32
t=np.arange(81)*dt
x=(np.arange(1000)-500)*dx
T=np.arange(12,46,3)
D=np.array([.64,1.60,2.88,4.16,5.12])
def centroid(a):
    w=(a[:,:,:2]**2).sum(-1)
    return 320/(2*np.pi)*np.unwrap(np.angle((w*np.exp(2j*np.pi*x/320)).sum(1)))
class Fit:
    def __init__(self,a):
        self.a=a
        self.spl=[spline_filter(u,order=5) for u in a.transpose(2,0,1)]
        self.height=np.array([np.max(np.hypot(a[:,:,0],a[:,:,1]))]*2+[np.max(abs(a[:,:,2]))])
        self.center=centroid(a)
        self.x0=self.center[0]
        self.u0=np.polyfit(t[T],self.center[T],1)[0]
    def obs(self,tt,xx,which):
        r=np.broadcast_arrays(tt/dt,500+xx/dx)
        return np.stack([map_coordinates(self.spl[i],r,order=5,prefilter=False,mode='mirror') for i in which],-1)
    def err(self,p,mode,s=T,d=D):
        x0,u,b=p
        tt=t[s,None];xx=x0+u*tt
        which={'scalar':[2],'joint':[0,1,2]}.get(mode,[0,1])
        y,z=[self.obs(tt+f*b*d,xx+f*d,which)/self.height[which] for f in (1,-1)]
        if mode=='envelope':y,z=(np.linalg.norm(a,axis=-1) for a in (y,z))
        if mode=='phase':y,z=(a/np.linalg.norm(a,axis=-1,keepdims=True) for a in (y,z))
        return (y-z).ravel()
    def solve(self,mode='charged',bias=0):
        start=self.u0+bias
        test=np.linspace(-2,2,41)
        cost=[np.mean(self.err((self.x0,start,b),mode)**2) for b in test]
        low=np.array([self.x0-5,self.u0-.2,-2.]);hi=np.array([self.x0+5,self.u0+.2,2.])
        sol=least_squares(self.err,[self.x0,start,test[np.argmin(cost)]],bounds=(low,hi),args=(mode,),xtol=1e-11,ftol=1e-11,gtol=1e-11)
        p=sol.x
        tail=self.err(p,mode,np.arange(47,70,2),np.array([1.12,2.24,3.52,4.80]))
        energy=np.linalg.norm(self.obs(t[T],p[0]+p[1]*t[T],[0,1]),axis=1)
        return np.r_[p,np.mean(sol.fun**2)**.5,np.mean(tail**2)**.5,np.linalg.cond(sol.jac),min(energy)/self.height[0],self.u0]
    def ray(self,x0,u):
        return self.obs(t,t*u+x0,[0,1,2])
def phase(a):return np.unwrap(np.arctan2(a[:,1],a[:,0]))
def invert(rest,moving):
    p=phase(rest);q=phase(moving)
    if np.any(np.diff(p)<=0) or np.any(np.diff(q)<=0):return np.full(10,np.nan)
    # Construct the inverse of a smooth interpolant on the lab-time axis.
    tr=np.linspace(0,t[-1],8193)
    ph=make_interp_spline(t,p,k=9)(tr)
    if np.any(np.diff(ph)<=0):return np.full(10,np.nan)
    age=np.interp(q,ph,tr)
    y=make_interp_spline(t,rest,k=9)(age)
    amplitude=lambda a:np.hypot(a[:,0],a[:,1])
    sr=rest[:,2]
    if np.all(np.diff(sr)<0) and np.all(np.diff(moving[:,2])<0):
        st=PchipInterpolator(-sr,t,extrapolate=False)(-moving[:,2])
    else:st=np.full_like(t,np.nan)
    rate=lambda y,l,r:(y[r]-y[l])/(t[r]-t[l])
    return np.array([rate(age,16,64),rate(age,0,80),rate(age,16,40),rate(age,40,64),max(abs(amplitude(y)-amplitude(moving))),max(abs(y[:,2]-moving[:,2])),rate(st,16,64),st[64]-age[64],np.max(abs(age-age[0]-rate(age,0,80)*t)),q[0]-p[0]])
