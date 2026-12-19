import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
tags={'l':'weak','m':'mixed','p':'pure'}
def mode(a,k):
 return a.reshape(len(a),25,5)@np.exp(2j*np.pi*np.arange(5)*k/5)/5
def phase(a):
 z=mode(a,2)
 return np.r_[0,np.angle(np.sum(z[1:]*z[:-1].conj(),axis=1)).cumsum()]
def features(a):
 a=(1+a)/(1+a.mean(1,keepdims=True))-1
 z=mode(a,2)
 b=mode(a,1)
 p=np.linalg.norm(z,axis=1)
 u=mode(a,0).real
 r=np.sum(z*z,axis=1)/p**2
 return np.column_stack([u.mean(1),np.linalg.norm(u-u.mean(1)[:,None],axis=1),p,np.linalg.norm(b,axis=1),abs(r),np.sum(abs(z)**4,axis=1)/p**4])
def design(x,k):
 return np.column_stack([x]+[(x-np.roll(x,i,axis=0))/i for i in [4,12,32,64][:k]])
def train(q,k,reg):
 z=np.load(f'../../round858/memory/fold_{tags[q]}_1.0_0.0625_4320_10000_145.npz')
 a=z['A'];y=z['Y'];u=z['R']*1e-6
 f=features(a)
 d=(features(a+.001*y)-features(a-.001*y))/.002
 x=d-CubicSpline(np.arange(len(f)),f)(np.arange(len(f)),1)*u[:,None]
 X=design(x,k)[540:4001];v=u[540:4001]
 scale=np.mean(X**2,0)**.5
 w=np.linalg.lstsq(X/scale,v,rcond=reg)[0]/scale
 return w,np.mean((v-X@w)**2)**.5/np.mean(v**2)**.5
def test(q,folder,n,k):
 b='863/third' if q=='p' else '860/memory'
 def read(d,tag,N):
  return np.load(f'../../round{d}/{tag}_{q}200_.04_{N}_2.npy')[:,0]
 a=read(b,'isolated',1080)
 y=[];x=[]
 for tag in ['return' if folder.startswith('875') else 'pair','inverse']:
  r=read(folder,tag,n)
  v=CubicSpline(phase(a),np.arange(len(a)),extrapolate=False)(phase(r))
  y.append(v-np.arange(len(r)))
  x.append(design(features(r)-CubicSpline(np.arange(len(a)),features(a))(v),k))
 return (y[0]-y[1])/2+(0 if folder.startswith('875') else .37986),(x[0]-x[1])/2
cases=[('873/symmetric',720,540),('875/return',720,540),('887/smooth',720,580),('888/separation',1080,720)]
if __name__=='__main__':
 for k in [0,2,4]:
  for reg in [.1,.01,.001]:
   for q in tags:
    w,err=train(q,k,reg)
    out=[]
    for folder,n,i in cases:
     try:u,X=test(q,folder,n,k)
     except FileNotFoundError:continue
     t=slice(i,n-7)
     out.append(np.mean((u-X@w)[t]**2)**.5/np.mean(u[t]**2)**.5)
    print(k,reg,q,round(err,3),np.round(out,3))
