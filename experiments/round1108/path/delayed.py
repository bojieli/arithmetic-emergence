from pathlib import Path
import numpy as np
base=Path('/tmp/r1103')
out=Path('delayed');out.mkdir(exist_ok=True)
def process(row):
 gpu,tag,T,h,dt,v,b,linear,pad=row.split()
 T=int(T);h=float(h);v=float(v);b=int(b)
 a=np.memmap(base/(tag+'.bin'),dtype=float,mode='r')
 n=round(240/h)
 raw=a[-(T+1)*(2*n+1)*5:].reshape(T+1,2*n+1,5)
 t=np.arange(T+1);q=raw[:,:,0]+1j*raw[:,:,1]
 I=abs(q)**2
 archive=h*np.floor(t*v/h+.5)
 sites=h*np.arange(-n,n+1)
 def taper(y,r):return .5+.5*np.cos(np.pi/40*np.clip(abs(y)-r+40,0.,40.))
 def sample(z):
  L=len(z);j=np.floor((z-archive[:L])/h).astype(int)
  u=(z-archive[:L])/h-j
  assert j.min()>=-n+3 and j.max()<=n-4
  V=[q[t[:L],n+j+k] for k in range(-3,5)]
  for d in range(1,8):V=[((k+d-u)*V[k+3]+(u-k)*V[k+4])/d for k in range(-3,5-d)]
  return V[0]
 y=(archive-v*t)[:,None]+sites
 smooth=t*v+(y*taper(y,239)*I).sum(axis=1)/(taper(y,239)*I).sum(axis=1)
 smoothq=sample(smooth)
 mass=np.sqrt((1-np.cos(2*np.pi/5))/4)
 k=b*np.angle(q[0,n+1]*q[0,n-1].conj())/(2*h)
 initial=k/np.hypot(k,mass)
 z=np.zeros(T+1)
 speed=np.clip(initial,-.45,.45)
 budget=width=1e6
 assert h<2
 for i in range(2,T):
  e=0.
  if i>=320:
   j=i-320
   off=archive[j]-z[j]
   width=min(width,n*h-160-abs(off))
   assert width>=0
   y=sites+off
   use=abs(y)<160
   f=I[j,use]*taper(y[use],160)
   e=f@y[use]/f.sum()
   budget=min(budget,320-np.max(abs(sites[use]+archive[j]-z[i])))
  speed=min(.45,max(-.45,speed+.007/80**2*e))
  z[i+1]=z[i]+min(.45,max(-.45,speed+.15/80*e))
 probe=z[:-10]
 left=archive[:-10]+h*np.floor((probe-archive[:-10])/h)-3*h
 slack=10-np.maximum(abs(left-z[10:]),abs(left+7*h-z[10:])).max()
 assert min(slack,budget)>0
 np.savez_compressed(out/(tag+'.npz'),smooth=smooth,smoothq=smoothq,receiver=probe,receiverq=sample(probe),budget=budget,width=width,slack=slack,initial=initial)
for file in ['plan','extra','follow','more']:
 for row in (base/file).read_text().splitlines():process(row)
