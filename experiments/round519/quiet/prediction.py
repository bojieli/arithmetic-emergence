from lock import *
from design import weight,periods4
import numpy as np
periods=np.r_[periods4,312.54,393.78]
for _,dt,S,v,D,times,k in plans:
    t=np.arange(0,2*S+D+max(times)+.05,.1)
    F=np.zeros_like(t);G=F.copy();u=F.copy()
    for delay in times:
        for i,q in enumerate([1,-2,1]):
            a=t-i*S-delay;b=2*np.pi/D
            F+=q*np.where((a>0)&(a<D),2/D*np.sin(.5*b*a)**2,0)/len(times)
            G+=q*np.where(a>0,np.where(a>D,a-D/2,(.5*a*a+(np.cos(b*a)-1)/b**2)/D),0)/len(times)
            u+=q*np.where(a>0,np.where(a>D,1.,(a-np.sin(b*a)/b)/D),0)/len(times)
    print(k,'max z',round(max(G)*v,5),'peak velocity',round(max(u)*v,6),'lag',round(np.trapezoid(1-np.sqrt(1-u*u*v*v),t),6),'peak acc',max(abs(F))*v)
    for key,a in [('force',F),('offset',F*G),('accel2',F**2),('speed2',u**2)]:
        weights=np.abs(a@np.exp(2j*np.pi*t[:,None]/periods))/sum(abs(a))
        print(key,*[f'{z:.5g}' for z in weights])
