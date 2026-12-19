from pathlib import Path
import numpy as np
for name in ['native','dilation','abelian','generic']:
 with open(name+'.bin','rb') as f:
  K=np.fromfile(f,'d',125*125).reshape(125,125)
  A,m=np.fromfile(f,'d',2)
  F=np.fromfile(f,'d',750).reshape(6,125)
 e,V=np.linalg.eigh(K)
 print(name)
 for k in [0,2]:
  Y=F[k]+1j*F[k+1]
  for mode,f,omega in [('neutral',abs(Y)**2,0),('harmonic',Y**2,2*m)]:
   amp=abs(V.T@f)**2/125
   y=(m*m+e/2)**2*amp
   print(k,mode,'rms2',y.sum(),'susceptibility',sum(y[1:]/(e[1:]-omega**2)))
   if k==0:
    for l in np.unique(e.round(7)):
     s=np.isclose(e,l,atol=1e-7)
     if amp[s].sum()>1.e-6:print('  ',l,round(amp[s].sum(),7),round(y[s].sum(),7))
