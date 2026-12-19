import numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
def read(d,k,q,n):
 a=np.loadtxt(Path(d)/f'{k}_{q}200_.04_{n}_2.txt').reshape(n+1,2,3,10)[:,0]
 assert np.isfinite(a).all() and (a[:,:,0]==np.arange(n+1)[:,None]).all()
 return a
def analyze(n,windows):
 t=np.arange(n+1)
 if n==720:
  def step(x):
   u=np.clip(.5+(t-x)/300,0,1)
   return u**3*(10+u*(-15+6*u))
  err=abs(read('.','pair','w',n)[:,1,7]+.0031655*(step(300)-step(420))).max()*1e6
  print('empty trace error',err,err<.1)
 z=[]
 for q,tag in zip('lmp',['weak','mixed','pure']):
  ref=read('../../round863/third' if q=='p' else '../../round860/memory','isolated',q,1080)
  def age(k):
   v=read('.',k,q,n)
   print(q,k,'motion',abs(v[:,:,3]).max())
   assert abs(v[:,:,3]).max()<.0001
   y=np.stack([CubicSpline(r,np.arange(1081),extrapolate=False)(a[:windows[-1][1]+1]) for r,a in zip(ref[:,:,6].T,v[:,:,6].T)])
   assert np.isfinite(y).all()
   return (y-t[:y.shape[1]])*1e6
  a,b=age('pair'),age('inverse')
  f=np.load(f'{tag}_1.0_0.125_1100_10000_145.npz')['R'][:a.shape[1]]
  odd=(a-b)/2
  if n==1080:
   width=np.ptp(odd[:,720:1073],axis=1)
   print(q,'odd range',width,'pass',width>1000 if q=='l' else width<(1200 if q=='m' else 2000))
  z.append(np.stack([a,b,odd,(a+b)/2,np.broadcast_to(f,a.shape)]))
 for q,v in zip('mp',z[1:]):
  d=v-z[0]
  for i,j in windows:
   k=t[i:j+1];u=k-k.mean()
   s=d[:,:,i:j+1]@u/(u@u)
   print(q,i,j,'R36 pair inverse odd even forecast',s[:,1],'odd minus forecast R28 R36 R42',s[2]-s[4],abs(s[2]-s[4])<3)
  if n==720:
   err=d[2,:,-1]-d[4,:,-1]
   print(q,'age720',d[:,1,-1],err,abs(err)<350)
if __name__=='__main__':analyze(720,[(600,720),(630,720)])
