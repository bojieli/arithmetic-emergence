import numpy as np
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
def centroid(W):
    t=np.arange(1101); z=np.arange(-84,85,2)
    def sample(f,x):
        k=np.clip(np.searchsorted(z,x)-1,0,len(z)-2)
        c=f.c[:,k,t]
        d=x-z[k]
        return c[3]+d*(c[2]+d*(c[1]+d*c[0]))
    power=(abs(W)**2).sum(axis=2)
    def integ(y):return CubicSpline(z,cumulative_trapezoid(y,z,axis=1,initial=0),axis=1)
    a=integ(power);b=integ(power*z)
    x=np.zeros(1101)
    def diff(f):return sample(f,x+40)-sample(f,x-40)
    for _ in range(6):x=diff(b)/diff(a)
    v=savgol_filter(x,41,3,deriv=1)
    x=savgol_filter(x,41,3)
    phi=np.unwrap(np.angle(sample(CubicSpline(z,W[:,:,0],axis=1),x)))
    return x,v,phi
