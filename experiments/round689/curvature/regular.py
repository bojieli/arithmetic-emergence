import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.signal import savgol_filter
from observer import field
def infer(a,h,lo,hi,scale):
    Z,F,_=field(a,h)
    t=np.unwrap(np.angle(Z))/(2*np.pi)
    t+=np.rint(lo-t[0])
    good=np.r_[True,t[1:]>np.maximum.accumulate(t[:-1])]
    z=Z[good];p=t[good]
    if p[0]>lo+.01 or p[-1]<hi-.01:return {}
    e=np.linspace(lo,hi,round((hi-lo)*64)+1)
    d=(e[1]-e[0])*2*np.pi
    b=np.interp(e,p,np.log(np.abs(z)))
    def filt(x,k=0):
        return savgol_filter(x,13,3,deriv=k,delta=d)
    ratio=np.interp(e,p,scale*F[good]/z)
    first=filt(b,1)
    den=1+first**2-filt(b,2)
    sq=(first*filt(ratio.imag)-filt(ratio.real))/den
    if np.any(sq<=0) or not np.isfinite(sq).all():return {}
    q=cumulative_trapezoid(1/np.sqrt(sq),e,initial=0.)
    return dict(curve=np.interp(.5*q[-1],q,e),fraction=np.interp(.5*(lo+hi),e,q)/q[-1],minDen=min(den))
