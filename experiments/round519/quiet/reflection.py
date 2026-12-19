import numpy as np
from lock import *
from scipy.integrate import cumulative_trapezoid
import subprocess
for _,dt0,S,v,D,times,k in plans:
 T=2*S+D+int(max(times))+2100
 t=np.arange(0,T+.05,.1);a=np.zeros_like(t);u=a.copy();z=a.copy()
 for delay in times:
    for i,q in enumerate([1,-2,1]):
        x=t-i*S-delay;b=2*np.pi/D
        a+=q*np.where((x>0)&(x<D),2/D*np.sin(.5*b*x)**2,0)*v/len(times)
        z+=q*np.where(x>0,np.where(x>D,x-D/2,(.5*x*x+(np.cos(b*x)-1)/b**2)/D),0)*v/len(times)
        u+=q*np.where(x>0,np.where(x>D,1.,(x-np.sin(b*x)/b)/D),0)*v/len(times)
 monop=u*u/2-(z*a+u*u)/3
 for L in ([500,800,1300] if k=='dip' else [500]):
    for h in ([1,.5] if k=='dip' else [1]):
        raw=subprocess.check_output(['./reflection',str(T),str(L),str(h)],input=np.stack([monop,z]).tobytes())
        d0,d1=np.frombuffer(raw,dtype=float).reshape(-1,2).T
        cum=lambda f:cumulative_trapezoid(f,t,initial=0)
        for w in [.394591845,.407]:
            data=np.load(f'native_{w}_4.npz')
            Q=(1-data['X'][-1].mean())*data['r'][-1]
            dx=-Q*cum(cum(d1));dv=-Q*cum(d1)
            lag0=w*Q*cum(d0);lag1=w*Q*cum(z*d1)
            for i in [-19801,-1]:
                print(k,L,h,w,t[i],'dx dv phase0 phase1 Ekin',*[f'{x[i]:.7g}' for x in (dx,dv,lag0,lag1,-w*cum(u*dv))],flush=True)
