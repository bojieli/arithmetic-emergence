import numpy as np,sys
from pathlib import Path
sys.path.insert(0,str(next(Path('../..').glob('round600/*/bands.py')).parent))
from bands import *
for code,M in zip(['n','c'],make(5)):
    e,K=kernels(M);e[0]=0
    a=e[1]
    for rate in [8,16]:
        d=np.fromfile('d%s_%d.out'%(code,rate)).reshape(-1,8)
        dt=1/rate
        om=2/dt*np.arcsin(dt*np.sqrt(e)/2)
        S=(K[1]**2@K.T/625)@((e+2*a)/(e-4*a+dt*dt*a*a))
        eps=np.array([1e-4,2.5e-5,6.25e-6])
        f=(d[:,2::2]+d[:,3::2])/(2*eps**2)
        print(code,rate,'target',S,'shape err',abs(d[:,0]-10*np.cos(om[1]*np.arange(len(d)))).max())
        for lo in [0]:
            for hi in [240,600,1200]:
                t=np.arange(lo,hi+1)
                u=t/hi
                V=np.column_stack([np.ones(len(t)),u,u*u,np.sin(om[1:]*t[:,None]),np.cos(om[1:]*t[:,None])])
                c=np.cos(2*om[1]*t)
                z=c-V@np.linalg.lstsq(V,c,rcond=None)[0]
                read=-4*z/(z@c)
                out=read@f[t]
                ext=(16*out[1:]-out[:-1])/15
                print(hi,'gain',np.linalg.norm(read),'tangent',read@d[t,1],'local',out,'extra',ext)
