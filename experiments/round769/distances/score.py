from pathlib import Path
import numpy as np
from init import c
Q=.8879636367810232
def load(tag):
 a=np.loadtxt(f'tour_{tag}_{h}_760_2.txt')
 assert a.shape==(761*3*(1+(tag!='iso')),8)
 x=a[a[:,2]==R].reshape(761,-1,8)
 assert np.isfinite(x).all() and np.array_equal(x[:,0,0],np.arange(761))
 return x
def estimate(D):
 a=load('pair'+str(D))[start:]
 t=a[:,0,0];u=t-t.mean()
 y=a[:,0,3]-a[:,1,3]
 X=np.column_stack([np.ones(len(t)),u,u*u/2,np.sin(2*w*t),np.cos(2*w*t)])
 coef=np.linalg.lstsq(X,y,rcond=None)[0]
 clock=1-np.polyfit(t,a[:,:,6],1)[0].mean()/w
 return [D,coef[2],clock,np.mean((y-X@coef)**2)**.5]
def analyze(z):
 d,a,s,r=z.T
 if np.any(z[:,:3]<=0):print('nonpositive',z);return
 def slope(d,v):return -np.polyfit(np.log(d),np.log(v),1)[0]
 ex=np.array([slope(d,v) for v in (a,s)])
 loo=np.array([[slope(np.delete(d,i),np.delete(v,i)) for v in (a,s)] for i in range(len(d))])
 err=np.array([a*d*d/(2*c**3*Q)-1,s*d/(c*Q)-1])
 print(len(d),'exponents',ex,'leave one out',loo.min(0),loo.max(0),'max errors',abs(err).max(axis=1),'pass',np.all(abs(ex-[2,1])<[.3,.15]) and np.max(abs(err))<.2)
for h in ['.08','.04']:
 for R in [36,28,42]:
  for start in [560,600]:
   try:
    ref=load('iso')[start:,0]
    w=np.polyfit(ref[:,0],ref[:,6],1)[0]
    z=np.array([estimate(D) for D in range(200,321,20)])
   except FileNotFoundError:continue
   print(h,R,start)
   if R==36:print(z)
   analyze(z);analyze(z[~np.isin(z[:,0],[200,240])])
