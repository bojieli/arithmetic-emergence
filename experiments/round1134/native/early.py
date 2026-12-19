"""Generalized R1115 integral allowing anisotropic Gaussian in rest coordinates."""
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline
from scipy.special import i0
from numpy.polynomial.legendre import leggauss
v=.5
s=np.sqrt(.75)
t=np.arange(401)
u=t*s
def field(v,factor,width,h=.1,n=40):
    l=np.arange(0,800+h,h)
    m2=(1-np.cos(2*np.pi/5))/4
    b=10.;W=70.;A=.009208151015845567
    out=np.zeros_like(u)
    for mu,w in zip(*leggauss(n)):
        r2=l*l*(1-mu*mu+(mu/width)**2)+b*b
        source=-.25*m2*A*A*l*factor*np.exp(-r2/W**2)*i0(2*b*l*np.sqrt(1-mu**2)/W**2)
        out+=w*CubicSpline(l,cumulative_trapezoid(source,l,initial=0))(u/(1-v*mu))
    return out
for label,factor,width in [('native',1,1/s),('matched',s,1/s),('axial',1,1)]:
    d=field(v,factor,width)-field(0,1,1)
    rms=lambda y:np.mean(y*y)**.5
    def stats(y):return rms(y),y.min(),y.argmin(),y.max(),y.argmax(),y[-1]
    print(label,'predicted RMS min t max t end',*stats(d))
    if '--test' not in sys.argv:continue
    p={'native':'compact/native5','matched':'../../round1131/matched/compact/matched5','axial':'../../round1126/axial/compact/axial5'}[label]
    q=np.load(p+'.npz')['nominal'][:401,4]
    ref=np.load('../../round1123/timestep/compact/rest.npz')['nominal'][:,4]
    y=q-CubicSpline(np.arange(len(ref)),ref)(u)
    print(label,'observed',*stats(y),'rel RMS',rms(y-d)/rms(y))
