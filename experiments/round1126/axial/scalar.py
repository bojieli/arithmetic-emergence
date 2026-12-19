from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import i0
from scipy.integrate import cumulative_trapezoid as integ
from numpy.polynomial.legendre import leggauss
W=70.
A=.009208151015845567
m=np.sqrt((1-np.cos(2*np.pi/5))/4)
def initial(v,s,h=.1,N=40):
    ell=np.arange(0,800+h,h)
    b=10.
    g=-.5*m*m*A*A*ell*np.exp(-(ell**2+b**2)/W**2)
    avg=np.zeros_like(s)
    for mu,w in zip(*leggauss(N)):
        a=g*i0(2*ell*b*np.sqrt(1-mu**2)/W**2)
        F=CubicSpline(ell,integ(a,ell,initial=0))
        avg+=w*.5*(F(s/(1-v*mu))-F(s))
    return avg
