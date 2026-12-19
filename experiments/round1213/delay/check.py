from jobs import *
import numpy as np
from scipy.interpolate import PchipInterpolator
for h in [.25,.125]:
 r,a=[np.loadtxt(name(h,k,64,k)) for k in [0,1]]
 b=np.loadtxt(f'data/check{h}.dat')
 np.testing.assert_array_equal(r[:257],b[:257])
 np.testing.assert_array_equal(r[:256],a[:256])
 print('onset',h,'difference',a[256]-b[256])
 res=[]
 for d in [a,b]:
  t=d[:,0];x=d[:,6]
  T=np.r_[0,np.cumsum(np.sqrt(.25**2-np.diff(x)**2/.95))]
  w=np.where((t>=192)&(t<=272))[0]
  i,j=np.where(T[w][None,:]-T[w][:,None]>=32)
  i=w[i];j=w[j]
  rates=[]
  for o in [7,11]:
   def phase(q):return -np.unwrap(np.angle((q[:,o]+1j*q[:,o+1])/(q[0,o]+1j*q[0,o+1])))
   y=PchipInterpolator(phase(r),t)(phase(d))
   rates.append(1e6*((y[j]-y[i])/(T[j]-T[i])-1))
  res.append(np.array([*rates,rates[1]-rates[0]]))
 print('max ppm change',np.max(abs(res[0]-res[1])),'max position change',max(abs(a[:,6]-b[:,6])))
