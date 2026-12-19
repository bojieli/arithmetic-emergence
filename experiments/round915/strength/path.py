import numpy as np
from scipy.signal import savgol_filter
c=.712768189823743
obs=np.load('observed.npz')
for amp,tag in [('1','full'),('.75','three'),('.5','half')]:
 y=obs[amp]
 delta=y[3]-y[1]
 def correction(q,w):
  d=np.loadtxt(f'../../round840/source/{tag}_{q}200_.04_720_2.txt').reshape(721,2,3,10)[:,0,1,3]
  x=savgol_filter(d,w,3)
  v=savgol_filter(d,w,3,deriv=1)
  return x*v*1e6/c**2
 for w in [17,31,49,65,91]:
  z=correction('mw',w)-correction('ww',w)
  for lo in [480,600,660]:
   t=np.arange(lo,721)
   a,b=np.polyfit(t,np.stack((delta,z)).T[t],1)[0]
   print(tag,w,lo,'fixed minus moving, predicted, remaining',np.round([a,b,a-b],4))
