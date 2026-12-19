import numpy as np
from scipy.signal import savgol_filter,periodogram
J=[0,1,2,-2,-1]
for k in ('x','v'):
 y=np.array([np.load(f'data/b_260_{j}_opp_2_0.05_1100.npz')[k] for j in J])
 z=y[:,900:1081]
 print(k,'late mean',z.mean(1),'RMS',np.sqrt((z*z).mean(1)),'max',abs(z).max())
 f,p=periodogram(y[:,400:1081],detrend='linear')
 print('angular peak frequencies',2*np.pi*f[p.argmax(1)])
 if k=='x':
    for l in (41,81,121,201):
        v=savgol_filter(y,l,3,deriv=1)[:,900:1081]
        print('additional smoothing',l,'rms velocity',np.sqrt((v*v).mean()),'kin proxy ppm',-.5e6*(v*v).mean())
