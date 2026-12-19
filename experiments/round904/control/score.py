import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
t=np.arange(721)
def phase(f,j):
 if j<3:return np.loadtxt(str(f)+'.txt').reshape(-1,2,3,10)[:,0,j,6]
 a=np.load(str(f)+'.npy')[:,0].reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 return np.r_[0,np.angle((a[1:]*a[:-1].conj()).sum(1))].cumsum()
def gap(R,j):
 def age(q):
  ref=phase(Path(f'../../round860/memory/isolated_{q}200_.04_1080_2'),j)
  tag='mw' if q=='m' else 'ww'
  prefix=str(R) if R else '../../round840/source/full'
  p=phase(Path(f'{prefix}_{tag}200_.04_720_2'),j)
  return CubicSpline(ref,np.arange(len(ref)),extrapolate=False)(p)
 x=1e6*(age('m')-age('l'))
 assert np.isfinite(x).all()
 return x
def rate(x,i):return np.polyfit(t[i:],x[i:],1)[0]
if __name__=='__main__':
 f=np.load('../../round899/phase/shift0.npz')['R'][:,0,1]
 f=1e6*(f[1]-f[0])
 for j in [1,0,2,3]:
  base=gap(0,j)
  for R in [24]:
   try:y=gap(R,j)
   except FileNotFoundError:continue
   d=CubicSpline(t,y-base)(200/.712768189823743+np.arange(201))
   rms=np.mean((d-d[0])**2)**.5
   print('R',R,'detector',[28,36,42,'fixed'][j],'early rms',rms,rms<200)
   for level in [1,10,100]:
    a=np.where(abs(y-base)>level)[0]
    print('first change above',level,a[0] if len(a) else None)
   for i in [480,600]:
    a,b,c=map(lambda q:rate(q,i),[base,y,f])
    print(i,'original split linear',a,b,c,'halved',abs(b-c)<abs(a-c)/2)
f=Path('-10_mw200_.04_720_2.txt')
if f.is_file():
 e=abs(np.loadtxt(f).reshape(-1,2,3,10)[:,0]-np.loadtxt('../../round791/uniform/uniform_mw200_.04_720_2.txt').reshape(-1,2,3,10)[:,0])[:,:,[3,6]].max()
 print('zero-mask error',e,e<1e-7)
