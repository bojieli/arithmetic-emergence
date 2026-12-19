from init import c
import numpy as np
from pathlib import Path
qs=np.load('integrals.npz')
def energy(tag,h,law,f):
    a=qs[tag+h[1:]]
    return f*f*(a[0]+a[1]+a[2]*f+a[3]*f*f+a[4]+a[5+(law=='tour')])
print('label, D, tag, f, Q_late, Q_matched, R_unit, R_5point, R_smooth, ppm (E-Qlate-R)/E, ppm matched, ppm matched smooth E and smoothed R')
for law,h in [('uniform','.04'),('tour','.04'),('tour','.08')]:
    for D in [200,240]:
        for tag in ['weak','mixed']:
            for f in (['1','.25','.5','1.25'] if tag=='weak' else ['1']):
                if f=='1':
                    p=Path('../../round764/composition')/(law+'_'+tag[0]+str(D)+'_'+h+'_440_2.txt')
                    if not p.exists():continue
                    a=np.loadtxt(p)
                    H=-a[a[:,2]==36,7].reshape(441,-1)[:,int(tag=='mixed')]
                else:
                    p=Path('../../round763/source')/(f+'_'+law+'_pair'+str(D)+'_'+h+'_440_2.txt')
                    if not p.exists():continue
                    H=-np.loadtxt(p)[:,2]
                q=H*D/c
                e=energy(tag,h,law,float(f))
                s=energy(tag,h,'uniform',float(f))
                R=np.diff(q)@np.diff(q)
                r=(q[:-4]-8*q[1:-3]+8*q[3:-1]-q[4:])/12
                r=r@r
                # local cubic regression with 11-point window
                v=np.arange(-5,6)
                g=np.linalg.pinv(np.array([v**j for j in range(4)]).T)[1]
                w=np.convolve(q,g,'valid')
                w=w@w
                late=q[390:].mean()
                m=np.interp(D/c+np.arange(80,101),np.arange(len(q)),q).mean()
                print(law,h,D,tag,f,*['%.8g'%z for z in (late,m,R,r,w,1e6*(e-late-R)/e,1e6*(e-m-r)/e,1e6*(s-m-w)/s)])
