import numpy as np
from pathlib import Path
from init import c
qs=np.load('integrals.npz')
dirs={r:next(Path('../../round'+str(r)).glob('*/score.py')).parent for r in (759,762,763,764)}
def E(tag,h,law,f=1):
    a=qs[tag+h[1:]]
    return f*f*(a[0]+a[1]+a[2]*f+a[3]*f*f+a[4]+a[5+(law=='tour')])
def read(r,key):
    p=dirs[r]/(law+'_'+key+'_'+h+'_440_2.txt')
    if not p.exists(): return None
    a=np.loadtxt(p)
    if r==762:return -a[:,2]
    return a[a[:,2]==36,7].reshape(441,-1)
for law,h in [('tour','.04'),('tour','.08'),('uniform','.04')]:
    e=np.array([E(t,h,law) for t in ('weak','mixed')])
    print('Q_E',law,h,e,'E',e*4*np.pi*c**3,'ratio',e[1]/e[0])
    for D in [200,240]:
        def show(name,q):
            y=np.atleast_1d(q[390:].mean(0))*D/c
            j=y/e[:len(y)] if name!='WW' else y/e[0]
            print(D,name,'Qobs',y,'obs/E',j,'early/E',np.atleast_1d(q[350:390].mean(0))*D/c/(e[:len(y)] if name!='WW' else e[0]))
            if 'vac' in name:
                Q=np.atleast_2d(q.reshape(441,-1))*D/c
                radiated=(np.diff(Q,axis=0)**2).sum(0)
                print('   radiated Q, fraction, excess over radiated after deficit',radiated,radiated/e[:len(y)],(e[:len(y)]-y-radiated)/e[:len(y)])
        z=str(D)
        pair=read(759,'pair'+z)
        if pair is not None:show('WW',read(759,'iso')-pair)
        show('W->vac',read(762,'pair'+z))
        w,m,p=[read(764,k+z) for k in ('w','m','mw')]
        if w is not None and m is not None:
            show('W,M->vac',-np.stack((w[:,0],m[:,1]),axis=1))
            if p is not None:show('W,M->pair',np.stack((m[:,0],w[:,1]),axis=1)-p)
print('R763 factor, Qobs, Q_E, obs/E, Gcorr-free obs/E')
for line in (dirs[763]/'results.log').read_text().splitlines():
    if ' signal ' not in line:continue
    law,h,z,f,_,s=line.split()[:6]
    f=float(f)
    Q=float(s)*.8879636367810232
    e=E('weak',h,law,f)
    print(law,z,f,'%.8f %.8f %.8f %.8f'%(Q,e,Q/e,Q/E('weak',h,'uniform',f)))
