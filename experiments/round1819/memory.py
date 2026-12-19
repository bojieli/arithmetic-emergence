from pathlib import Path
import numpy as np
from itertools import combinations
s=Path('../round1799/sensor/remote.py').read_text()
exec(s[s.index('def maximum'):s.index('def sample')])
def memory(a,width):
 t=np.arange(4801)*.5
 assert a.shape==(4801,2,3,13) and np.isfinite(a).all()
 late=(t>=(1350 if width==72 else 1850))&(t<=2300)
 assert 1200+width+np.max(a[late,:,:,-1])/np.sqrt(.95/4)<t[late][0]
 for site in range(3):
  z=a[:,:,:,4*site:4*site+4]
  p=np.unwrap(np.angle(z[...,::2]+1j*z[...,1::2]),axis=0)
  slope=(p[1000,:,0]-p[200,:,0])/400
  for sign in [1,2]:
   y=(p[:,:,sign]-p[:,:,0])/slope
   y=(y[late]-y[1000]).reshape(-1,4)
   rates=max(maximum(y[:,i]-y[:,j],t[late],64)[0] for i,j in combinations(range(4),2))
   yield site,sign,rates,np.ptp(y,axis=1).max(),np.ptp(y[-1]),np.max(abs(y))
if __name__=='__main__':
 for path,width in [('../round1817/zero',576),('../round1817/half',576),('zero',72),('one',72)]:
  folder=Path(path)
  if not (folder/'summary.txt').exists():continue
  a=np.stack([np.loadtxt(folder/f'phase-{scale}-.125-{e}.txt')[:,1:] for scale in ['1.25','1.5'] for e in ['0','.08','-.08']],axis=1)
  for row in memory(a.reshape(4801,2,3,13),width):print(folder,width,*row)
