import numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
from functools import lru_cache
root=Path(__file__).resolve().parents[2]
t=np.arange(1081)
@lru_cache(None)
def get(tag,q):
 p=root/('round863/third' if q=='p' else 'round865/reverse' if tag=='reverse' else 'round860/memory')
 a=np.loadtxt(p/f'{tag}_{q}200_.04_1080_2.txt').reshape(1081,2,3,10)[:,0]
 if q!='p':
  folder,label={'isolated':('round791/uniform','uniform'),'pulse':('round850/pulse','pulse'),'reverse':('round852/reverse','reverse')}[tag]
  ref=np.loadtxt(root/folder/f'{label}_{q}200_.04_720_2.txt').reshape(721,2,3,10)[:,0]
  err=np.max(abs((a[:721]-ref)[:,:,[3,6]]))
  print(tag,q,'prefix',err,'pass',err<1e-5)
 return a
def age(q,tag='pulse',end=1080):
 a=get('isolated',q);b=get(tag,q)
 y=np.array([CubicSpline(a[:,i,6],t,extrapolate=False)(b[:end+1,i,6]) for i in range(3)])
 assert np.isfinite(y).all()
 return 1e6*(y-t[:end+1])
def forecast(q):
 tag=dict(l='weak',m='mixed',p='pure')[q]
 return np.load(root/f'round858/memory/{tag}_1.0_0.125_1100_10000_145.npz')['R'][:1081]
def rate(z,i,j):
 return np.polyfit(t[i:j+1],z[...,i:j+1].T,1)[0]
def main(q):
 z=age(q)-age('l');f=forecast(q)-forecast('l')
 print(q,'ages',z[1,720::180],f[720::180])
 for i in [540,720,900]:
  print(i,rate(z,i,i+180),'forecast',rate(f,i,i+180))
 a=z[:,720:];b=z[:,720:721]
 for name,v in [('curvature',f[720:]),('zero rate',b),('constant late',b+rate(z,540,720)[:,None]*t[:361])]:
  print(name,'RMS',np.mean((a-v)**2,axis=1)**.5)
def reverse():
 a=age('m',end=1079)-age('l',end=1079)
 b=age('m','reverse',1079)-age('l','reverse',1079)
 f=forecast('m')-forecast('l')
 for i,j in [(720,900),(900,1079)]:
  o=rate((a-b)/2,i,j);e=rate((a+b)/2,i,j);g=rate(f,i,j)
  print(i,j,'odd even forecast pass',o,e,g,(abs(o-g)<4)&(abs(e)<.2*abs(o)))
if __name__=='__main__':
 for job in [lambda:main('m'),lambda:main('p'),reverse]:
  try:job()
  except FileNotFoundError as e:print('pending',e)
