import numpy as np
from pathlib import Path
for j in range(3):
 times=[]
 for d in [100,180,280]:
  prev=None
  for h in ('.2','.1','.05'):
   p=Path(f'{j}_{d}_{h}.txt')
   if not p.exists() or not p.stat().st_size:continue
   a=np.loadtxt(p)
   assert np.isfinite(a).all() and np.allclose(a[:,0],np.arange(10*d+201)/10)
   t=a[:,0];z=a[:,1::2]-a[:,2::2]
   i=t>=d-6
   amp=np.max(abs(z[i]),axis=0)
   cross=np.flatnonzero(abs(z[:,0])>=1e-7)
   trigger=t[cross[0]] if len(cross) else np.nan
   if h=='.05':times.append(trigger)
   print(j,d,h,'peak',*['%.4g'%v for v in amp],'pre %.2g'%abs(z[t<d-8,0]).max(),'trigger',trigger,'err',np.nan if prev is None else round(abs(prev-z[i,0]).max()/amp[0],6))
   prev=z[i,0]
 if len(times)==3:print('speed',180/(times[-1]-times[0]))
