from pathlib import Path
import sys
import numpy as np
from scipy.signal import butter,sosfiltfilt
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round1114/transfer')
import receiver as a
v=.4
a.s=np.sqrt(1-v*v)
a.tau=a.s*a.t
h=.5
dt=.05
ref=Path('../../round1141/space/compact/rest')
x=a.wave(ref)['phase']
def shift(v):
    s=np.sqrt(1-v*v)
    k=v*a.m/s
    f=np.sin(k*h/2)**2
    om=lambda D:2/dt*np.arcsin(.5*dt*np.sqrt(a.m*a.m+D))
    return (om(4*f*(1+f/3)/h**2)-v*k)/s/om(0)-1
def low(y,s):return sosfiltfilt(butter(4,.3,fs=2*np.pi/s,output='sos'),y)
t=a.t[:7501];u=a.s*t
y=CubicSpline(a.t,low(x,1.))(u)
def scaled(path,w):
    s=np.sqrt(1-w*w)
    q=a.wave(Path(path))['phase']
    assert u[-1]<=s*a.t[-1]
    return (CubicSpline(s*a.t,low(q,s))(u)-y-a.m*shift(w)*u)/w**2
G3=scaled('../../round1137/spatial/compact/axial',.3)
G5=scaled('../../round1141/space/compact/axial',.5)
w=(v*v-.3**2)/(.5**2-.3**2)
pred=y+v*v*((1-w)*G3+w*G5)+a.m*shift(v)*u
pred-=pred[0]
def peak(z):
    best=(-1,)
    for i in range(2000,len(t)):
        j=i+int(np.ceil(1000/a.s))
        if j>=len(t):break
        e=(z[j:]-z[i])/(u[j:]-u[i])*1e6
        l=abs(e).argmax()
        best=max(best,(abs(float(e[l])),i,j+l,e[l]))
    return best
def evaluate(tag,z):
    out=a.inverse(x,z)
    slope=1e6*(a.fit(z,2000,7500)/a.fit(np.interp(u,a.t,x),2000,7500)-1)
    print(tag,'restricted matched,whole,worst',slope,1e6*((out[-1]-out[2000])/(u[-1]-u[2000])-1),peak(out-u))
    return out
est=evaluate('forecast',pred)
if '--verify' in sys.argv:
    z=Path('compact/axial')
    a.comparison(ref,z)
    meas=evaluate('observed',a.wave(z)['phase'][:len(t)])
    print('max interval prediction error',peak(meas-est))
