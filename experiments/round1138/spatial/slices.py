import numpy as np
from pathlib import Path
import sys
def measure(line):
 gpu,tag,T,h,dt,v,b,linear,pad=line.split()
 T=int(T);h=float(h);dt=float(dt);v=float(v);b=int(b)
 src=Path(sys.argv[1])/(tag+'.bin')
 if not src.exists():return
 a=np.memmap(src,dtype=float,mode='r')
 d=round(240/h)
 raw=a[-(T+1)*(2*d+1)*10:].reshape(T+1,2*d+1,10)
 t=np.arange(T+1);q=raw[:,:,5]+1j*raw[:,:,6];z=h*np.arange(-d,d+1)
 center=np.floor(t*v/h+.5)*h
 intensity=abs(q)**2;centroid=intensity@z/intensity.sum(axis=1)
 def field(offset):
  off=offset+v*t-center
  k=d+np.floor(off/h).astype(int)
  f=off/h-(k-d)
  p=0.
  for l in range(-3,5):
   w=np.prod([(f-m)/(l-m) for m in range(-3,5) if m!=l],axis=0)
   p+=w*q[t,k+l]
  return p
 paths=np.array([field(x) for x in [-4.,-2.,0.,2.,4.,centroid+center-v*t]])
 s=np.sqrt(1-.3**2);lab=np.arange(2000,7901)
 Z=np.arange(-64,65)
 def sample(x,r):
  # For each x the fractional time offset for motion is constant across frames.
  k=np.floor(r).astype(int);f=r-k
  a=field(x);p=0.
  for l in range(-3,5):
   w=np.prod([(f-m)/(l-m) for m in range(-3,5) if m!=l],axis=0)
   p+=w*a[k+l]
  return p
 out=np.stack([sample(s*X,lab+.3*X/s) if v else sample(X,lab*s) for X in Z],axis=1)
 # Check sensitivity to time interpolation with 12 nodes at named endpoints
 def alt(x,r):
  k=np.floor(r).astype(int);f=r-k
  a=field(x);p=0.
  for l in range(-5,7):
   w=np.prod([(f-m)/(l-m) for m in range(-5,7) if m!=l],axis=0)
   p+=w*a[k+l]
  return p
 ids=np.array([2174,3256])
 check=np.stack([alt(s*X,ids+.3*X/s) if v else alt(X,ids*s) for X in Z],axis=1)
 np.savez_compressed('slices/'+sys.argv[2]+tag+'.npz',paths=paths,out=out,check=check,centroid=centroid+center)
Path('slices').mkdir(exist_ok=True)
for row in (Path(sys.argv[1])/'plan').read_text().splitlines():measure(row)
