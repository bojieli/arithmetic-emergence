import numpy as np
from scipy.interpolate import CubicSpline
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid
def observe(job,side,width,z,W):
 t=np.arange(len(W))
 p=(abs(W)**2).sum(axis=2)
 X=np.full(len(t),side*job[1]/2)
 def integral(y):return CubicSpline(z,cumulative_trapezoid(y,z,axis=1,initial=0),axis=1)
 def sample(f,x):
    k=np.clip(np.searchsorted(z,x)-1,0,len(z)-2)
    d=x-z[k]
    c=f.c[:,k,t]
    if len(c)==3:return c[2]+d*(c[1]+d*c[0])
    return c[3]+d*(c[2]+d*(c[1]+d*c[0]))
 def diff(f):return sample(f,X+width)-sample(f,X-width)
 a=integral(p);b=integral(p*z)
 for _ in range(6):X=diff(b)/diff(a)
 V=savgol_filter(X,41,3,deriv=1)
 X=savgol_filter(X,41,3)
 sensor=CubicSpline(z,W[:,:,0],axis=1)
 val=sample(sensor,X)
 grad=(sample(sensor.derivative(),X)/val).imag
 return X,V,np.unwrap(np.angle(val)),min(abs(val/val[0])),grad
