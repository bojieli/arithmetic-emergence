import numpy as np
from pathlib import Path
cases={'top':13,'high':1,'bottom':7,'low':14,'selected':None}
for name,k in cases.items():
 d=np.loadtxt(name+'.txt')
 r=np.loadtxt('../../round665/rotation/random665%02d_1e-05_.05.txt'%k if k else '../../round654/formation/gaussian_1e-05_.05.txt')
 a=d[::10];b=r[:len(a)]
 assert np.array_equal(a[:,0],b[:,0])
 for t in [40000,200000]:
  if t>a[-1,0]:continue
  i=(a[:,0]>t-10000)&(a[:,0]<=t)
  x=a[i,1:3].mean(0);y=b[i,5:7].mean(0)*4*np.pi
  print(name,t,'cartesian',x,'radial',y,'relative',x/y-1)
