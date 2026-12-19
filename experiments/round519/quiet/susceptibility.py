from lock import *
import numpy as np
from pathlib import Path
def fit(t,y,P):
 X=np.stack([np.ones_like(t),t-t.mean(),np.cos(t*2*np.pi/P),np.sin(t*2*np.pi/P)],1)
 b=np.linalg.lstsq(X,y,rcond=None)[0]
 return b[2]-1j*b[3]
def finite(D,P):
 t=np.linspace(0,D,8193)
 return np.trapezoid(2/D*np.sin(np.pi*t/D)**2*np.exp(-2j*np.pi*t/P),t)
for w,P in [(.394591845,312.535974),(.407,393.782541)]:
 d=np.load(f'weak_{w}_120_0.002_1_0.05_500_3675.npz')
 t=d['t'];a=(t>=220)&(t<=3500)
 for key in ['peak','cent']:
    amp=fit(t[a],(d[key]-d['e150'])[a],P)
    for L,dt,S,v,D,x,k in plans:
        ratio=v/.002*finite(D,P)/finite(120,P)*(1-np.exp(-2j*np.pi*S/P))**2*np.mean(np.exp(-2j*np.pi*np.asarray(x)/P))
        predicted=amp*ratio
        T=round(2*S+D+max(x))+2100
        file=Path(f'{k}_{w}_{D}_{v}_1_{dt}_{L}_{T}.npz')
        q=[w,key,k,abs(amp),abs(predicted)]
        if file.exists():
            z=np.load(file);b=z['t']>=T-2000
            y=(z[key]-z['e150'])[b]
            obs=fit(z['t'][b],y,P)
            q += [abs(obs),np.angle(obs/predicted),abs(obs-predicted),np.std(y)]
        print(*[f'{v:.5g}' if isinstance(v,float) else v for v in q])
