import numpy as np
from scipy.interpolate import CubicSpline
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid
from pathlib import Path
t=np.arange(721)
c=.712768189823743
def read(d,k,q,n=720):
 return np.loadtxt(Path('../../round'+d)/f'{k}_{q}200_.04_{n}_2.txt').reshape(n+1,2,3,10)[:,0]
B=read('791/uniform','uniform','w')[:,1,7]
G=read('791/uniform','uniform','w')[:,1,9]
def compare(q,j,w):
 r=read('863/third' if q=='p' else '860/memory','isolated',q,1080)[:,j]
 a=read('791/uniform','uniform',{'l':'ww','m':'mw','p':'pw'}[q])[:,j]
 b=read('896/source' if q=='p' else '883/replay','replay',q)[:,j]
 age=CubicSpline(r[:,6],np.arange(1081),extrapolate=False)
 z=(age(b[:,6])-age(a[:,6]))*1e6
 x=savgol_filter(a[:,3]-r[:721,3],w,3)
 v=savgol_filter(a[:,3]-r[:721,3],w,3,deriv=1)
 assert max(abs(v))<c
 # First-order spatial Taylor approximation to the scalar and exact SR velocity factor.
 k=(1+B+x*G)*(1-np.sqrt(1-(v/c)**2))
 d=np.stack([z,*[1e6*cumulative_trapezoid(s,t,initial=0) for s in [-x*G,k]]],axis=1)
 return d
for j in [1,0,2]:
 for w in [17,31,49,65,91]:
  d=np.array([compare(q,j,w) for q in 'lmp'])
  for lo in [480,540,600]:
   u=t[lo:]-t[lo:].mean()
   y=np.einsum('ijk,j->ik',d[:,lo:],u)/(u@u)
   y=np.c_[y,y[:,0]-y[:,1]-y[:,2]]
   if j==1 and w==49:print('observed spatial kinetic residual',lo,y)
   print(j,w,lo,'differential residuals',y[1:,-1]-y[0,-1])
