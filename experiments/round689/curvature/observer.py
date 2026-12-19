import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
x,z=np.divmod(np.arange(25),5)
w=np.where(x==0,1.,.30901699437494745)*np.exp(-4j*np.pi*z/5)
nbr=np.array([5*((x+1)%5)+z,5*((x-1)%5)+z,5*x+(z+x)%5,5*x+(z-x)%5])
def field(a,h):
    X=a[:,0,:]
    S=a*a-1
    Q=S[:,0,:]
    M=.5*Q-.125*Q[:,nbr].sum(1)
    f0=-.5*X*M
    c=np.array([73920,13860,0,-9240,-2464,0,2016,264,-231])/625000
    M+=.25*Q-((S[:,1::2]+S[:,2::2])*c[None,:,None]).sum(1)
    G=(16*(2*X-a[:,5]-a[:,6])-(2*X-a[:,11]-a[:,12]))/(300*h*h)
    return (X-1)@w,(-.5*X*M-G)@w,f0@w
def infer(a,h,lo,hi,scale):
    # lo,hi are local unwrapped phase in cycles only
    Z,F,Fwrong=field(a,h)
    t=np.unwrap(np.angle(Z))/(2*np.pi)
    t+=np.rint(lo-t[0])
    if t[0]>lo+1e-6 or t[-1]<hi-1e-6 or np.min(np.diff(t))<=0:return {}
    theta=t*2*np.pi
    b=CubicSpline(theta,np.log(np.abs(Z)))
    d=b(theta,1)
    den=1+d*d-b(theta,2)
    def curv(acc):
        ratio=acc/Z
        sq=(d*ratio.imag-ratio.real)/den
        if np.any(sq<=0) or not np.isfinite(sq).all():return np.nan,np.nan
        e=np.r_[lo,t[(t>lo)&(t<hi)],hi]
        q=cumulative_trapezoid(np.interp(e,t,1/np.sqrt(sq)),e,initial=0.)
        return np.interp(.5*q[-1],q,e),np.interp(.5*(lo+hi),e,q)/q[-1]
    mid,frac=curv(scale*F)
    n=np.arange(len(t))
    count=np.interp(.5*np.interp([lo,hi],t,n).sum(),n,t)
    return dict(curve=mid,wrong=curv(scale*Fwrong)[0],count=count,raw=.5*(lo+hi),fraction=frac,scaleError=abs(mid-curv(F)[0]),minDen=np.min(den))
