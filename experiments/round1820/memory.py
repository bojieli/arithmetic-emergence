from pathlib import Path
import numpy as np
from itertools import combinations
s=Path('../round1799/sensor/remote.py').read_text()
exec(s[s.index('def maximum'):s.index('def sample')])
def memory(a,width):
 t=np.arange(2401)*.5
 assert a.shape==(2401,2,3,13) and np.isfinite(a).all()
 late=(t>=630)&(t<=1150)
 assert 480+width+np.max(a[late,:,:,-1])/np.sqrt(.95/4)<t[late][0]
 for site in range(3):
  z=a[:,:,:,4*site:4*site+4]
  p=np.unwrap(np.angle(z[...,::2]+1j*z[...,1::2]),axis=0)
  slope=(p[500,:,0]-p[100,:,0])/200
  for sign in [1,2]:
   y=(p[:,:,sign]-p[:,:,0])/slope
   y=(y[late]-y[500]).reshape(-1,4)
   rates=max(maximum(y[:,i]-y[:,j],t[late],64)[0] for i,j in combinations(range(4),2))
   yield site,sign,rates,np.ptp(y,axis=1).max(),np.ptp(y[-1]),np.max(abs(y))
for f in sorted(Path('.').glob('*/summary.txt')):
 rows=f.read_text().splitlines()
 if len(rows)!=9:continue
 assert all(r.split()[4]=='True' for r in rows)
 folder=f.parent
 h=rows[0].split()[0]
 a=np.stack([np.loadtxt(folder/f'phase-{scale}-{h}-{e}.txt')[:,1:] for scale in ['1.25','1.5'] for e in ['0','.08','-.08']],axis=1)
 for row in memory(a.reshape(2401,2,3,13),72):print(folder,*row)
