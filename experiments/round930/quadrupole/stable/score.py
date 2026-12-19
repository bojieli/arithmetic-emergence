import numpy as np
for h in [2,1,.5]:
 def field(r):
  x=np.load(f'{r}forecast_mixed_200_{float(h)}_0.125.npz')['x']
  return 1e6*(x[1,0,:721]-x[0,0,:721])
 a=field(-10)
 for r in [24,48,80]:
  b=field(r)
  for lo in [480,600]:
   t=np.arange(lo,721)
   print(h,r,lo,'unmodified masked change',np.polyfit(t,np.stack([a,b,b-a]).T[t],1)[0])
