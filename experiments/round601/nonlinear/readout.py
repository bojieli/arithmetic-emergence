import numpy as np,sys
from pathlib import Path
sys.path.insert(0,str(next(Path('../..').glob('round600/*/bands.py')).parent))
from bands import *
def read(n,comp):
    M=make(n//125)[int(comp)]
    e,K=kernels(M);e[0]=0
    T=K[1]**2@K.T/n
    a=e[1]
    exact=T@((e+2*a)/(e-4*a))
    print('N comparator exact',n,comp,exact)
    for rate in (8,16):
        dt=1/rate
        omega=2*np.arcsin(dt*np.sqrt(a)/2)/dt
        amp=2*dt*np.sin(omega)/np.sin(dt*omega)
        goal=T@((e+2*a)/(e-4*a+dt*dt*a*a))
        print('rate',rate,'target',goal)
        d=np.fromfile(('c' if comp else 'n')+str(n)+'_'+str(rate)+'.out').reshape(-1,8)
        eps=np.array([.001,.00025,.0000625])
        Y=np.column_stack([d[:,1],(d[:,2::2]+d[:,3::2])/(2*eps**2)])
        for end in ([600,1200,2400] if n==125 else [2400,6000,12000,18000,30000]):
            t=np.arange(2,end+1)
            wt=np.sin(np.pi*(t-2)/(end-2))**12
            gain=(-4*n*n/amp**2)*2*wt*np.cos(2*omega*t)/wt.sum()
            print(end,'fit',gain@Y[t],'gain',np.linalg.norm(gain),'peak local first order',np.max(abs(d[t,0])))
for args in [(125,False),(125,True),(625,False)]:read(*args)
