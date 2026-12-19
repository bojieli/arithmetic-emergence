import numpy as np
from pathlib import Path
import sys
dest=Path('readings');dest.mkdir(exist_ok=True)
m=np.sqrt((2-2*np.cos(4*np.pi/5))/8)
t=np.arange(8001);T=t[-1];h=.5;n=480
s=np.sqrt(.75);g=1/s
i=2393;j=3548;ids=np.array([i,j])
def raw(tag):
 path=Path(sys.argv[1])/(tag+'.bin')
 v=.5 if tag=='wide' else 0.
 a=np.memmap(path,dtype='f8',mode='r')
 q=a[-(T+1)*961*10:].reshape(T+1,961,10)
 u=q[:,:,5]+1j*q[:,:,6]
 aim=t*v
 origin=h*np.floor(aim/h+.5)
 base=h*np.arange(-n,n+1)
 z=base+origin[:,None]
 power=abs(u)**2
 def sample(where,epochs=t):
  p=(where-origin[epochs])/h
  j=np.floor(p).astype(int);f=p-j;j+=n
  assert min(j)>=3 and max(j)<=2*n-4
  vals=[u[epochs,j+k] for k in range(-3,5)]
  for d in range(1,8):
   vals=[((k+d-f)*vals[k+3]+(f-k)*vals[k+4])/d for k in range(-3,5-d)]
  return vals[0]
 def centroid(weight):
  y=power*weight
  return (y@base)/y.sum(1)+origin
 offset=z-aim[:,None]
 paths=dict(nominal=aim,direct=centroid(1.),taper=centroid(.5+.5*np.cos(np.pi*np.clip((abs(offset)-199)/40,0.,1.))))
 for R in [20,40,64]:
  paths['hann'+str(R)]=centroid(.5+.5*np.cos(np.pi*np.clip(abs(offset)/R,0.,1.)))
 for K in [21,101]:
  d=paths['direct']-aim;cs=np.r_[0,d.cumsum()]
  paths['trailing'+str(K)]=aim+(cs[t+1]-cs[np.maximum(0,t+1-K)])/np.minimum(t+1,K)
 fixed=np.stack([sample(aim+Z*np.sqrt(1-v*v)) for Z in range(-8,9)])
 # Longer delays ensure admissible queries with the higher speed limit
 k=.5/h*np.angle(u[0,n+1]*u[0,n-1].conj())
 speed=k/np.hypot(k,m)
 lag=480;wait=14
 x=np.zeros(T+1);budget=width=1e5
 for it in range(2,T):
  e=0.
  if it>=lag:
   w=it-lag
   delta=origin[w]-x[w]
   y=base+delta;use=abs(y)<160
   width=min(width,80-abs(delta))
   assert width>=0
   f=power[w,use]*(.5+.5*np.cos(np.pi/40*np.clip(abs(y[use])-120,0.,40.)))
   e=(f@y[use])/f.sum()
   budget=min(budget,lag-max(abs(z[w,use]-x[it])))
  speed=min(.65,max(-.65,speed+.007/(120**2)*e))
  x[it+1]=x[it]+min(.65,max(-.65,speed+.15/120*e))
 slack=wait-max(abs(x[wait:]-x[:-wait]))-4
 assert min(slack,budget)>0
 paths['causal']=x
 output=dict(fixed=fixed,k=k,slack=slack,width=width,budget=budget)
 for key,xx in paths.items():
  output[key]=xx;output[key+'q']=sample(xx)
 def point(Z,p):
  epochs=ids+v*Z/s if v else ids*s
  j=np.floor(epochs).astype(int);f=epochs-j
  q=0.
  for k in range(-p+1,p+1):
   w=np.prod([(f-l)/(k-l) for l in range(-p+1,p+1) if l!=k],axis=0)
   q+=w*sample(v*(j+k)+(s if v else 1.)*Z,j+k)
  return q
 for N in [4,6]:
  output['endpoint'+str(N)]=np.stack([point(Z,N) for Z in range(-64,65)],axis=1)
 np.savez_compressed(dest/(sys.argv[2]+tag+'.npz'),**output)
for tag in sys.argv[3:]:raw(tag)
