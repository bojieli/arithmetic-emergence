import sys,numpy as np
from pathlib import Path
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
for r,root in enumerate(sys.argv[1:],start=1):
 d,b=[np.loadtxt(Path(root)/f't{r}_12_250_{u}_{j}.dat') for u,j in [(22,3 if r==1 else 2),(0,0)]]
 t=d[:,0]
 vel=lambda y:np.polyfit(t[210:],y[210:],1)[0]
 phase=lambda x:-np.unwrap(np.angle(x[:,69]+1j*x[:,70]))
 for label,w in [('carrier',d[:,60]/d[:,31]),('combined',d[:,62]/(d[:,31]+2*d[:,32])),('energy',d[:,63]/d[:,11])]:
    tau=np.r_[0,np.cumsum(np.sqrt(1-np.diff(savgol_filter(w,31,2))**2))]
    pred=vel(CubicSpline(t,phase(b))(tau))
    print(r,label,vel(w),(vel(phase(d))-pred)/vel(phase(b)))
