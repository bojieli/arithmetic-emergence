import stretch984 as mod
import numpy as np
from pathlib import Path
import sys
def traces(q,m):
 k,h,dt,n=m
 return np.load(f'd{k}_fields_{mod.model.tag[q]}_{h}_{dt}_{n}.npz')
if __name__=='__main__':
 mod.model.state=traces
 for k in sys.argv[1:]:
  s=int(k)
  mod.model.T=np.arange(2185)
  v=[]
  for q in 'lmp':
   o,e,*_=mod.forecast(q,(s,1.,.0625,4))
   v.append(np.array([o,e])[:,2096:2177].mean(1))
  z=np.array(v)
  print('delay stretch',s,'ages odd/even',z,'rms',np.mean(z*z,0)**.5,'normalized',np.mean(z*z,0)**.5/s)
