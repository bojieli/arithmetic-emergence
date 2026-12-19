import numpy as np
from scipy.signal import savgol_filter,fftconvolve
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline
from pathlib import Path
for name in ['cal','wide','ec']:
 d=np.load(name+'-traces.npz')
 for key in sorted(d.files):
    style,w,D,v,h,dt,L,T=key.split('_')
    if D not in ('0','120') or v!='0.02':continue
    a=d[key];r=d[key.replace('_'+D+'_'+v+'_','_0_0_')]
    x=a[10];t=a[0]
    vel=savgol_filter(x,41,3,deriv=1,delta=.5)
    tau=cumulative_trapezoid(np.sqrt(1-vel**2),t,initial=0)
    obs=(t>=float(D)+40)&(t<=float(D)+560)
    def ph(y,n):
        z=(y[11]+1j*y[12])*np.exp(-1j*float(w)*t)
        if n:z=fftconvolve(z,np.hanning(n)/np.hanning(n).sum(),'same')
        return np.unwrap(np.angle(z))+float(w)*t
    print(name,w,D,h,end=' ')
    for n in (0,41,81,151):
        ph0=ph(r,n);pr=CubicSpline(t,ph0)(tau)
        diff=ph(a,n)-pr
        s=lambda y:np.polyfit(t[obs],y[obs],1)[0]
        print('%+.4f'%(s(diff)/s(ph0-pr)),end=' ')
    print()
