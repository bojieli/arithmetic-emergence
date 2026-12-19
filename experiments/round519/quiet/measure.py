import numpy as np
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline
from pathlib import Path
def amplitudes(w,t,f,release):
 a=t>=release+100
 z=t[a]
 y=f[a]
 P=([732.12,183.67] if w<.4 else [1777.63,290.9])
 X=np.stack([np.ones_like(z),z-z.mean()]+[f(2*np.pi*z/p) for p in P for f in (np.sin,np.cos)],axis=1)
 b=np.linalg.lstsq(X,y,rcond=None)[0]
 return b[1],np.linalg.norm(b[2:4]),np.linalg.norm(b[4:]),np.std(X@b-y)
def radial(file):
 w=float(file[6:-4]);d=np.load(file)
 z=d['rest'];t=np.arange(len(z))*.5
 for k in d.files[1:]:
    for label,f in [('A',abs(d[k]/z)-1),('ph',np.unwrap(np.angle(d[k]/z)))]:
        print(w,k,label,*[f'{x:.7g}' for x in amplitudes(w,t,f,t[-1]-2100)],f[-1])
if __name__=='__main__':
 import glob
 for file in sorted(glob.glob('offset0.*.npz')):radial(file)
