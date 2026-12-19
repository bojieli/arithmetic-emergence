import numpy as np,sys
from pathlib import Path
from scipy.interpolate import CubicSpline
from scipy.signal import savgol_filter
def trace(path,amp):
 b,a=[np.loadtxt(Path(path)/f't1_{amp}_250_{s}.triple') for s in ['0_0','31_3']]
 t=a[:,0]
 phi=lambda x:-np.unwrap(np.angle(x[:,69]+1j*x[:,70]))
 W=a[:,60]/a[:,31]
 v=np.diff(savgol_filter(W,31,2))
 tau=np.r_[0,np.cumsum(np.sqrt(1-v*v))]
 P=CubicSpline(t,phi(b))(tau)
 resid=(phi(a)-P)/np.polyfit(t[210:],phi(b)[210:],1)[0]
 R=lambda x:np.sqrt(x[:,42]/x[:,31]-(x[:,60]/x[:,31])**2)
 return np.array([resid,R(a)/R(a)[0],CubicSpline(t,R(b))(tau)/R(b)[0]])
A,B=[trace(sys.argv[1],n) for n in (10,12)]
for lo,hi in [(0,105),(105,210),(210,315),(315,420),(210,420)]:
 print(lo,hi)
 for q in (A,B,B-A):
    y=q[:,lo:hi+1];print('rate, cumulative increment, end radius moving,rest',np.polyfit(np.arange(y.shape[1]),y[0],1)[0],y[0,-1]-y[0,0],*y[1:,-1])
