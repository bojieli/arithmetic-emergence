import numpy as np, math
from concurrent.futures import ProcessPoolExecutor
from score import compare,law
def run(args,traces=False):
 n,h,s,rise=args
 dt=h/4
 r=np.arange(0,420+h/2,h);R=np.array([128,160,192,240]);j=np.rint(R/h).astype(int)
 src=np.exp(-.5*(r/s)**2)/(2*np.pi*s*s)**(n/2)
 # radial Laplacian in flux form, half-step interfaces
 y=r[1:-1]/h
 vol=((y+.5)**n-(y-.5)**n)/n
 right=(y+.5)**(n-1)/vol/16;left=(y-.5)**(n-1)/vol/16
 q=np.zeros_like(r);old=q.copy(); x=np.zeros(4);last=x.copy();track=[]
 for it in range(round(368/dt)+1):
  t=it*dt
  if it%round(1/dt)==0:track.append(x.copy())
  a=(q[j-1]-q[j+1])/(2*h)
  last,x=x,2*x-last+dt**2*a
  amp=1 if not rise else np.sin(.5*np.pi*min(1,t/rise))**2
  diff=np.diff(q)
  nxt=2*q-old+dt**2*amp*src
  nxt[1:-1]+=right*diff[1:]-left*diff[:-1]
  nxt[0]+=2*n*diff[0]/16
  nxt[-1]=0
  if it==0:nxt*=.5
  old,q=q,nxt
 if traces:return {d:u[d-100:d+129] for d,u in zip(R,np.array(track).T)}
 out=[]
 for d,u in zip(R,np.array(track).T):
  t=np.arange(d+48,d+129);m=law(d,t);e=compare(u[t],m)
  out.append((n,h,s,rise,d,np.argmin(e)+2,*e,u[t[-1]]/m[n-2,-1]))
 return out
if __name__=='__main__':
 with ProcessPoolExecutor(8) as pool:
  for lines in pool.map(run,[(n,h,s,rise) for n in range(2,6) for h in [.5,.25] for s,rise in [(4,0),(8,0),(16,0),(8,24),(8,64)]]):
   for line in lines:print(*line)
