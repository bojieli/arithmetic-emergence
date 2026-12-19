from pathlib import Path
from functools import lru_cache
from scipy.interpolate import CubicSpline
import numpy as np
c=.712768189823743
root=Path('../../round931/retarded')
@lru_cache(None)
def charge(tag,r):
 a=np.load(root/f'{tag}_1.0_0.125.npy')
 j=int(r)
 b=CubicSpline(np.arange(j-6,j+8),a[:,j-6:j+8],axis=1)(r)
 return CubicSpline(np.arange(1081)-r,-r*b)
def cs(t,x):
 return CubicSpline(t,x,axis=-1)
def run(D,tag='mixed',src='weak',dt=.5,ref=0,acc=1,mode='full',iterations=8):
 d=D/c;r=ref or d
 t=np.arange(round(1072/dt)+1)*dt
 q=[charge(k,r) for k in (src,tag)]
 # i=0 receiver moving toward source, i=1 source moving toward receiver
 a=np.zeros((2,len(t)))
 history=[]
 for n in range(iterations):
  vv=cs(t,a).antiderivative();xx=vv.antiderivative()
  x=xx(t);v=vv(t)
  out=np.empty_like(x);b=np.empty_like(x)
  direct=x.copy()
  for i in range(2):
   j=1-i
   def past(f,u):return np.where(u<=0,0.,f(np.maximum(0.,u))[j])
   s0=t-d+x[i];s=s0
   for k in range(5):s=s0+past(xx,s)
   w=past(vv,s);p=past(vv.derivative(),s)
   assert np.max(abs(s-s0-past(xx,s)))<1.e-7
   assert max(abs(w))<.1 and max(abs(v[i]))<.1
   # The startup precedes the light cone of the ideal point.
   # q is a matched outgoing spherical waveform, with no motion until t=0.
   def evalq(u,k=0):return np.where(u < -r,0.,q[i](np.minimum(u,1080-r),k))
   Q=evalq(s);dr=t-s
   H=np.sqrt((1+w)/(1-w));K=Q*H
   Kp=H*(evalq(s,1)+acc*Q*p/(1-w*w))
   b[i]=-K/dr;direct[i]=-evalq(s0)/(d-x[i])
   gx=-(Kp+K/dr)/(dr*(1-w));gt=-(Kp+w*K/dr)/(dr*(1-w))
   out[i]=-(1-v[i]**2)*(gx+v[i]*gt)/(1+b[i])
   if mode=='linear':out[i]=-gx
   if mode=='sampling':out[i]=-(1-v[i]**2)*(-evalq(s0,1)/(d-x[i])-evalq(s0)/(d-x[i])**2-v[i]*evalq(s0,1)/(d-x[i]))/(1+direct[i])
  history.append(abs(out-a).max())
  if mode!='fixed' or n==0:a=out
  if mode=='fixed' and n==0:
   for i in range(2):a[i]=(q[i](t-d,1)+q[i](t-d)/d)/d
 kin=(1+b[0])*(1-np.sqrt(1-v[0]**2))
 sample=-q[0](t-d)/d-direct[0]
 yy=np.array([direct[0]-b[0],sample,kin])
 return t,cs(t,yy).antiderivative()(t),x,v,history
