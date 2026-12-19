import numpy as np
from pathlib import Path
def load(f): return np.loadtxt(f)
def accel(z,b,i,side,h):
 x=side*(b[:,i+1]/b[:,i]-z[:,i+1]/z[:,i])
 return 2*np.polyfit(h,x[-81:],2)[0]
for D in [160,128]:
 h=np.arange(48,129)
 means=[]
 for j in [1,2]:
  name='first' if j==1 else 'second'
  s,r,l=[load(f'{name}/tmain_{D}_{i}.dat') for i in [0,1,-1]]
  ref=s.copy()
  ref[:,1:9:2]+=s[:,9:17:2];ref[:,2:10:2]-=s[:,10:18:2]
  means.append([np.mean([accel(z,ref,i,1,h) for z in [r,l]]) for i in [5,7,1,3]])
 for sign in [1,-1]:
  if not Path(f't{D}_1_{sign}.json').exists():continue
  r,l,z=[load(f't{D}_{i}_{j}.dat') for i,j in [(1,0),(0,sign),(1,sign)]]
  b=r+l
  for ii,i in enumerate([5,7,1,3]):
   acc=np.array([accel(z,b,i,1,h),accel(z,b,i+8,-1,h)])
   ratio=acc/np.array(means)[::-1,ii]
   print(D,sign,i,'mixed/same probe response with fixed source',*ratio,'fractional force mismatch',2*abs(r[0,17]*acc[0]-l[0,17]*acc[1])/(r[0,17]*acc[0]+l[0,17]*acc[1]))
