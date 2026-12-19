from lock import *
from cal import predict
import numpy as np,subprocess,sys
from scipy.interpolate import CubicSpline
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
def run(arg):
 w,h,dt,L,S,v,D,times,k,T,match=arg
 output=Path(f'p_{k}_{w}_{h}_{dt}_{L}_{v}_{T}_{match}.npz')
 if output.exists():return
 t=np.arange(round(T/dt)+2)*dt
 a=np.zeros_like(t);u=a.copy();z=a.copy()
 for delay in times:
    for i,q in enumerate([1,-2,1]):
        x=t-i*S-delay;b=2*np.pi/D
        a+=q*np.where((x>0)&(x<D),2/D*np.sin(.5*b*x)**2,0)*v/len(times)
        z+=q*np.where(x>0,np.where(x>D,x-D/2,(.5*x*x+(np.cos(b*x)-1)/(b*b))/D),0)*v/len(times)
        u+=q*np.where(x>0,np.where(x>D,1.,(x-np.sin(b*x)/b)/D),0)*v/len(times)
 monop=u*u/2-(z*a+u*u)/3
 d=np.load(f'native_{w}_4.npz')
 Q=(1-d['X'][-1].mean())*d['r'][-1]
 r=np.arange(round(L/h)+2)*h;mask=r>d['r'][-1]
 base=CubicSpline(d['r'],np.stack([d['X']-1,d['P']],axis=0),axis=1)(r)
 base[0,mask]=-Q/r[mask,None,None]
 base[1,mask]=0.
 data=(base*r[None,:,None,None]).tobytes()+np.stack([a*predict(w,90)[2],z,z,u,monop],axis=1).tobytes()
 raw=subprocess.check_output(['./perturb',*map(str,[h,dt,L,T,Q*match])],input=data)
 y=np.frombuffer(raw,dtype=float).reshape(-1,12)
 W=y[:,:10].reshape(-1,2,5)@np.exp(4j*np.pi*np.arange(5)/5)
 np.savez_compressed(output,W=W,x=y[:,11]/y[:,10],E=y[:,10]*4*np.pi*h/25)
 print(output,flush=True)
def tests(w):
 for S,D,T,v in [(300,120,840,.02),(450,120,1140,.02),(620,240,1600,.012)]:
    L=1000 if S==620 else T+250
    for h,dt in [(1,.05),(.5,.025)]:yield (w,h,dt,L,S,v,D,[0],'new'+str(S),T,0)
 for L,dt,S,v,D,times,k in plans:
    T=round(2*S+D+max(times))+120
    for m in ([0,1] if k in ['all','allwide','dip'] else [0]):yield (w,1,.05,L,S,v,D,times,k,T,m)
    if k=='dip':yield (w,1,.05,1300,S,v,D,times,k,T,0)
if __name__=='__main__':
 jobs=[j for w in [.394591845,.407] for j in tests(w)]
 with ThreadPoolExecutor(10) as p:list(p.map(run,jobs))
