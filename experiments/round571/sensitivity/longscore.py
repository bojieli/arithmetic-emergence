import numpy as np,glob
from freeze import *
freq,an,bn,ac,bc=np.loadtxt('coupled_1000_4.txt').T
def prediction(t,charged):
 a,b,r=(ac,bc,.03560585) if charged else (an,bn,.07492333)
 x=t[:,None]*freq
 return r*t+np.sum((np.sin(x)*a+(np.cos(x)-1)*b)/freq,axis=1)
def slope(t,y):
 d=t-t.mean()
 return (d*y).sum()/(d*d).sum()
for path in ['neutral','charged']+sorted(glob.glob('weaklong/*.npz')):
 charged='charged' in path
 if path.endswith('npz'):d=np.load(path)
 else:d=None
 print(path)
 for lo,hi in [(200,2050),(1000,6400),(1000,10000),(10000,20000),(20000,30000),(30000,40000),(40000,50000),(1000,50000)]:
  t=np.arange(lo,hi+1);s=slope(t,prediction(t,charged))
  r=slope(t,d['dz'][t])/slope(t,d['z'][t]) if d is not None else np.nan
  print(lo,hi,'pred %.7f measured %.7f diff %.7f'%(s,r,r-s))
