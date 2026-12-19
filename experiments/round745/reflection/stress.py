from fit import *
from pathlib import Path
import csv
def scan(f,x0,mode):
    # vectorized coarse sweep over candidate slopes and shears independently
    u,b=np.meshgrid(np.linspace(-1,1,41),np.linspace(-2,2,25))
    U=u.reshape(-1,1,1);B=b.reshape(-1,1,1)
    tw=t[T[::2]][None,:,None];xx=x0+U*tw
    D0=D[1::2]
    which=[0,1] if mode=='charged' else [2]
    y,z=[f.obs(tw+s*B*D0,xx+s*D0,which)/f.height[which] for s in [1,-1]]
    cost=np.mean((y-z)**2,axis=(1,2,3))
    # identify nontrivial wave by comparing opposite-side signal power
    score=cost/(1e-12+np.mean(y*y+z*z,axis=(1,2,3)))
    j=np.argmin(score)
    start=np.array([x0,U[j,0,0],B[j,0,0]])
    sol=least_squares(f.err,start,bounds=([x0-5,-1.1,-2],[x0+5,1.1,2]),args=(mode,),xtol=1e-11,ftol=1e-11,gtol=1e-11)
    p=sol.x
    test=np.mean(f.err(p,mode,np.arange(47,70,2),np.array([1.12,2.24,3.52,4.8]))**2)**.5
    energy=np.min(np.linalg.norm(f.obs(t[T],p[0]+p[1]*t[T],which),axis=1))/f.height[which[0]]
    return np.r_[p,np.mean(sol.fun**2)**.5,test,energy,start[1:]]
def cpu(k,kind):
    a=np.fromfile(f'../../round740/covariant/{k}_{kind}.dat')
    return np.stack([a[7+i*(3000+32*7):7+i*(3000+32*7)+3000].reshape(1000,3) for i in range(81)])
def test():
    with open('stress.csv','w') as out:
        w=csv.writer(out)
        w.writerow('k kind mode x0 u b train late energy startU startB phase_rate scalar_rate max_phase_age_dev'.split())
        for k in [1,2]:
            def record(kind):return np.fromfile(f'../../round741/boost/0_{k}_{kind}_.002.dat').reshape(81,1000,3)
            a=record('boost')
            for name,y,x0,ref in [('GPU',a,0.,record('rest')),('mirror',np.roll(a[:,::-1],1,1),0.,record('rest')),('shifted',np.roll(a,36,1),36*.32,record('rest'))]+[(n,cpu(k,n),0.,cpu(k,'rest')) for n in ('boost','naive','noscalar')]:
                f=Fit(y)
                for mode in ['charged','scalar']:
                    p=scan(f,x0,mode)
                    rates=invert(ref[:,500],f.ray(*p[:2]))
                    w.writerow([k,name,mode,*p,rates[0],rates[6],rates[8]])
test()
