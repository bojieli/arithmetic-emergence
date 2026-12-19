import numpy as np,sys,os
from pathlib import Path
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round928/matrix')
from score import age,c
point={}
for line in open('../../round937/accelerations/transfer.txt'):
 d,s,r,w,*a=line.split()
 point[int(d),r[0]+s[0],w]=float(a[-1])
for pair in ['mm','pm','mp','pp']:
 f=Path(f'{pair}pilot1.0_0.02.npz')
 if not f.exists():continue
 src=Path('../../round928/matrix')
 old=src/f'{pair}pilot1.0_0.125.npz' if pair!='mm' else Path('../../round920/swap/wave1pilot1.0_0.125.npz')
 for d in [240,300]:
  def read(p):
   z=np.load(p)
   a=z['R'][:,list(z['D']).index(d),:,:1073]
   return (a[1]-a[0])*1e6
  a,b=read(old),read(f)
  cwd=Path.cwd()
  try:
   os.chdir(src)
   m=(age(pair,d,1)-age('w'+pair[1],d,1))*1e6
  except FileNotFoundError:continue
  finally:os.chdir(cwd)
  for key,t in [('post',2*d/c+np.arange(40,161)),('late',np.arange(900,1073))]:
   g=CubicSpline(np.arange(1073),np.vstack([a-m,b-m]).T)
   v=np.polyfit(t,g(t),1)[0]-point[d,pair,key]
   print(d,pair,key,'old and new scalar full remaining',np.round(v,5))
