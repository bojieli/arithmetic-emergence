from run import profiles
from pathlib import Path
import numpy as np
for path in sorted(Path('data').glob('w_*.npz')):
 _,p,D,j,k,h,dt,T=path.stem.split('_')
 if k=='uniform':continue
 a=np.load(path)
 t=a['t']
 tag=('mirror',5) if k in ('mirror','cut') else ('pred',4)
 z=np.load(f'../tide/{tag[0]}_220_{profiles[p][1]:.6f}_{tag[1]}_2_0.05.npz')['z'][t]
 pred=z[:,:,1]/z[:,:,0]
 obs=a['boost_64_2']/a['boost_64_0']
 err=obs-pred
 omega=(.394591845*(1-profiles[p][1]/220*(2 if tag[0]=='mirror' else 1.))+(.407 if p=='b' else .38798)*(1-profiles['a'][1]/220))
 print(k,p,j,'opposite sign angular frequency scale',omega)
 for i in [0,1,2]:
    s=err[:,i];sp=np.fft.fft(s);freq=np.fft.fftfreq(len(s))*2*np.pi
    band=abs(freq+omega)<.05
    power=np.sum(abs(sp[band])**2)/np.sum(abs(sp)**2)
    low=abs(freq)<.05
    print(i,'max',round(freq[np.argmax(abs(sp))],4),'fraction in band',round(power,5),'fraction low',round(np.sum(abs(sp[low])**2)/np.sum(abs(sp)**2),5))
