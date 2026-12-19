import sys
import numpy as np
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round943/center')
from demod import demod,c
def extract(a,b):
 x=demod(a[:,3]/c,a[:,6],65,1,2)[0]
 t=np.arange(480,681)
 y=CubicSpline(b[:,6],np.arange(len(b)),extrapolate=False)(a[t,6])
 assert np.isfinite(y).all()
 return tuple(np.polyfit(t,np.c_[x[t],1e6*(y-t)],1)[0])
def reference(q,j):
 iso='863/third' if q=='p' else '860/memory'
 return np.loadtxt(f'../../round{iso}/isolated_{q}200_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,j]
def measure(law,q,j=1):
 a=np.loadtxt(f'interim/{law}_{q}200_.04_720_2.txt').reshape(713,2,3,10)[:,0,j]
 return extract(a,reference(q,j))
if __name__=='__main__':
 for j in [1,0,2]:
  for law,eps in [('low',.004),('high',.008)]:
   y=[]
   for q in 'lmp':
    b=reference(q,j)
    a=b[:721].copy()
    a[:,3]=a[:,0]*eps*c
    gamma=np.sqrt(1-eps**2)
    a[:,6]=CubicSpline(b[:,0],b[:,6])(a[:,0]*gamma)
    assert np.max(abs(np.array(extract(a,b))-[eps,1e6*(gamma-1)]))<.01
    try:v,r=measure(law,q,j)
    except FileNotFoundError:continue
    err=r-1e6*(np.sqrt(1-v*v)-1)
    print(j,law,q,'v, v/eps, shift, residual',v,v/eps,r,err)
    y.append((v/eps,err))
   if len(y)==3:
    u,e=np.array(y).T
    print('passes',max(abs(u-1))<.02 and np.ptp(u)<.01,max(abs(e))<2 and np.ptp(e)<2)
   else:print('synthetic pass, pending',j,law)
