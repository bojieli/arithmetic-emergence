from pathlib import Path
import numpy as np
for f in sorted(Path('.').glob('weak*_spectrum.npz')):
 a=np.load(f)['spectrum'];print(f,len(a))
 for wi in range(6):
  vals=[]
  x=a[:,wi,:,:2].real
  for freq,y in x[-1]:
   b=np.argmin(abs(x[:,:,0]-freq),axis=1)
   v=x[np.arange(len(x)),b]
   if max(abs(v[:,0]-freq))>2e-5 or y<1e-9:continue
   z=np.log(v[:,1]);t=np.arange(len(v))
   m,c=np.polyfit(t,z,1);r2=1-np.var(z-m*t)/np.var(z)
   if m>.01 and r2>.8:vals.append((m,freq,y,r2))
  vals.sort(reverse=True)
  print(['j0','j0','j−2','j−2','j1','j1'][wi],['even','odd'][wi%2],[(round(float(freq),7),'%.3g'%y,'%.4g'%m,'%.3g'%r2) for m,freq,y,r2 in vals[:5]])
