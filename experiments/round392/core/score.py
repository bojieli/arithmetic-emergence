import numpy as np
from scipy.interpolate import CubicSpline
from scipy.signal import savgol_filter
from pathlib import Path
t=np.arange(421)
def rate(a):return np.polyfit(t[210:],a[210:],1)[0]
def measure(z,j):
 x=z[:,63]/z[:,11] if not j else z[:,j]
 start=65 if not j else j+3
 print('center',j,'speed, maxstep, residual, retention',rate(x),max(abs(np.diff(x))),0 if not j else max(abs(z[:,j+1])),z[-1,start+3]/z[0,11])
 return x,z[:,start+4:start+10:2]+1j*z[:,start+5:start+10:2]
for r in [1,2]:
 for n in [540,700]:
    pair=[]
    for v in [0,31]:
        fs=list(Path(f's{r}').glob(f'n{n}_s{r}_a12_dt250_v{v}_*.core'))
        if not fs:break
        pair.append(np.loadtxt(fs[0]))
    if not pair:continue
    print('species box',r,n)
    for j in [0,82,102]:
        x,b=measure(pair[0],j)
        if len(pair)<2:continue
        y,a=measure(pair[1],j)
        vals=[]
        for win in [31,15,61]:
            v=np.diff(savgol_filter(y,win,2))
            if max(abs(v))>=1:break
            tau=np.r_[0,np.cumsum(np.sqrt(1-v*v))]
            for col in range(3):
                p,q=[-np.unwrap(np.angle(z[:,col])) for z in [a,b]]
                vals.append(rate(p-CubicSpline(t,q)(tau))/rate(q))
        if len(vals)==9:print('primary min max',vals[0],min(vals),max(vals))
        else:print('invalid velocity')
