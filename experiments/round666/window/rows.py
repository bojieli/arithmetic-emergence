from pathlib import Path
import numpy as np
groups={}
for p in sorted(Path('.').glob('pole_*.npz')):
 _,w,h,R,N,start=p.stem.split('_')
 w=float(w)
 a=np.load(p);z=complex(a['z'])
 if z.imag>.1 or float(h)!=1 or (w<.415 and int(R)!=500) or int(N)!=4:continue
 gamma=-a['F'].sum()/(2*a['S'].sum()); P=a['P']
 groups.setdefault(w,[]).append((z.imag,gamma,P[3]/P.sum(),P[4]/P.sum(),float(a['res'])))
print('w, Omega, growth from flux, fractions in j=-1 and j=0, balance error')
for w,cases in sorted(groups.items()):
 for row in sorted(cases):
  print(w,*['%.8g'%v for v in row])
