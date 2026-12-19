import numpy as np,sys,os
from pathlib import Path
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round928/matrix')
from score import age,c
point={}
for line in open('../../round937/accelerations/transfer.txt'):
 d,s,r,w,*a=line.split()
 point[int(d),r[0]+s[0],w]=float(a[-1])
out={'post':[],'late':[]}
for pair in ['mm','pm','mp','pp']:
 src=Path('../../round928/matrix')
 old=src/f'{pair}pilot1.0_0.125.npz' if pair!='mm' else Path('../../round920/swap/wave1pilot1.0_0.125.npz')
 for d in [240,300]:
  def read(p):
   z=np.load(p)
   a=z['R'][:,list(z['D']).index(d),:,:1073]
   return (a[1]-a[0])*1e6
  scalar,full=read(old)
  direct,charged=read(f'{pair}_1.0_0.125.npz')
  check=np.load(f'../../round954/finite/scalar{pair}_-1_{d}_1.0_0.125.npz')['x'][:,0,:1073]
  err=max(abs(direct-1e6*(check[1]-check[0])))
  print('neutral check',d,pair,err)
  cwd=Path.cwd()
  try:
   os.chdir(src)
   m=(age(pair,d,1)-age('w'+pair[1],d,1))*1e6
  finally:os.chdir(cwd)
  for key,t in [('post',2*d/c+np.arange(40,161)),('late',np.arange(900,1073))]:
   g=CubicSpline(np.arange(1073),np.vstack([full,direct+full-scalar,direct+charged,scalar,direct]).T-m[:,None])
   v=np.polyfit(t,g(t),1)[0]-point[d,pair,key]
   print(d,pair,key,'linear neutralOnly both scalarLinear scalarFinite',np.round(v,5))
   out[key].append(v)
for k,x in out.items():print(k,'RMS',np.mean(np.array(x)**2,0)**.5)
