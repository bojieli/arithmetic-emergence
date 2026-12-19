from pathlib import Path
import numpy as np
m=.4156269377774534
base1=np.load('pole_0.407_1_500_4_2.9.npz')['x'][0]
base2=np.load('pole_0.407_1_500_4_18.96239.npz')['x'][0]
print('w h R N seed omega defect gamma flux_gamma Pj−1/P Pj0/P overlap carrier_flux')
for p in sorted(Path('.').glob('pole_*.npz')):
 _,w,h,R,N,t=p.stem.split('_')
 w=float(w);n=int(N)
 a=np.load(p);z=complex(a['z']);x=a['x'][0]
 first=z.imag<.1
 defect=((.81765014 if first else .67249851)-2*w+z.imag)/(m-w)
 ref=base1 if first else base2
 overlap=abs(np.vdot(x,ref))/(np.linalg.norm(x)*np.linalg.norm(ref))
 power=a['P'];gamma=-a['F'].sum()/(2*a['S'].sum())
 bg=np.load(f'core_{w}_{h}_{R}.npz')['flux'].sum()
 print(w,h,R,N,t,'%.9f %.6f %.5g %.5g %.6f %.6f %.6f %.6g'%(z.imag,defect,z.real,gamma,power[n-1]/power.sum(),power[n]/power.sum(),overlap,bg))
