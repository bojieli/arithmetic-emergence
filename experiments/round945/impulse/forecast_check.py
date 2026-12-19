import sys
from pathlib import Path
if '--partial' in sys.argv:
 from interim import *
else:
 from score import *
v1=np.array([1.002227,1.000006,.999136])
v3=np.array([1.007688,.995435,.994910])
r=np.array([-32.2660,-31.5622,-31.2702])
for law,e in [('low',.004),('high',.008)]:
 x=[]
 for i,q in enumerate('lmp'):
  try:v,y=measure(law,q)
  except FileNotFoundError:continue
  a=[v/e-1,v/e-v1[i],v/e-v3[i],y+.5*1e6*e**2,y-r[i]*(e/.008)**2]
  x.append(a)
  print(law,q,'v/e, rate, errors vs point ℓ1 ℓ13 rate vs point ℓ13',v/e,y,np.round(a,7))
 if len(x)==3:print('RMS',np.mean(np.array(x)**2,0)**.5)
