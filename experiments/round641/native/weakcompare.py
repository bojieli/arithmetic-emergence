from pathlib import Path
import numpy as np
for f in sorted(Path('.').glob('weak*_summary.npz')):
 a=np.load(f);y=a['measure'];t=(np.arange(len(y))+.5)*.2
 print(f,len(y))
 for l,r in [(.2,5),(1,10)]:
  print('M',l,r,'j peak_pred peak_median predicted_g*1e6 measured_g*1e6 R2 launch_pred launch_fit proj_fraction')
  k=(t>=l)&(t<=r)
  if k.sum()<3:continue
  for i,(j,f,g,c) in enumerate(a['pred']):
   freq,amp,norm=y[k,i].T
   u=np.log(amp);m,b=np.polyfit(t[k],u,1)
   r2=1-((u-m*t[k]-b)**2).mean()/u.var()
   print('%d %.9f %.9f %.6f %.6f %.6f %.4g %.4g %.4g'%(j,f,np.median(freq),1e6*g,m,r2,c,np.exp(b),np.median(amp/norm)))
