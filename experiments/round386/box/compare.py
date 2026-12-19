import sys,numpy as np,json
from pathlib import Path
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
t=np.arange(421)
def rate(x):return np.polyfit(t[210:],x[210:],1)[0]
def phase(a):return -np.unwrap(np.angle(a[:,69]+1j*a[:,70]))
for r,folder in enumerate(sys.argv[1:],1):
 d=Path(folder)
 p=next(d.glob(f'n540_s{r}_a12_dt250_v31_*.json'))
 ref=None
 for n in [540,700]:
    name=p.stem.replace('540',str(n))
    meta=json.loads((d/(name+'.json')).read_text())
    if ref is None:ref=meta['args'][1:]
    assert meta['args'][1:]==ref
    b,z=[np.loadtxt(d/(j+'.dat')) for j in [name.split('_v')[0]+'_v0_0',name]]
    x=z[:,63]/z[:,11]
    v=np.diff(savgol_filter(x,31,2))
    tau=np.r_[0,np.cumsum(np.sqrt(1-v*v))]
    pred=CubicSpline(t,phase(b))(tau)
    data=[rate(x),rate(z[:,64]/z[:,33]),rate(z[:,60]/z[:,31]),rate(phase(z)),rate(phase(b)),rate(phase(z))/rate(phase(b)),rate(pred)/rate(phase(b)),rate(phase(z)-pred)/rate(phase(b)),z[-1,12]/z[0,11],x[-1]]
    print(r,n,' '.join('%.10g'%a for a in data))
    if n==540:old=np.array(data)
 print('delta',*(np.array(data)-old))
