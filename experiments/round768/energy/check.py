from init import c,profile,data
from pathlib import Path
import numpy as np
idx,d,chi=data('tour')
assert np.allclose(d.mean(0),d.mean())
ratio=d.mean()/c**2
print('c, c², dbar, ratio, 4πc³',c,c*c,d.mean(),ratio,4*np.pi*c**3)
def init(tag):
    Q,U=profile(tag)
    U=U.reshape(2,125,-1)
    U-=U.mean(1,keepdims=True)
    return Q,U
def values(U,r):
    q=r/(c*.02)
    k=q.astype(int)
    z=q-k
    t=np.clip((96-r)/16,0,1)
    window=t**3*(10+t*(-15+6*t))
    return (U[:,:,k]*(1-z)+U[:,:,k+1]*z)*window
# V= (2u+u²)^T L (2u+u²)/64 on primitive graph, divided by 125.
def local(u,v):
    p2,p3,p4=[np.zeros(u.shape[1:]) for _ in range(3)]
    for j in (1,3):
        z=u[idx[:,j]]
        a=(u-z)**2/64
        p2+=4*a.mean(0)
        p3+=4*(a*(u+z)).mean(0)
        p4+=(a*(u+z)**2).mean(0)
    return np.stack([.5*(v*v).mean(0),p2,p3,p4])
def sphere(U):
    r=np.arange(6800)*.02
    u,v=values(U,c*r)
    coeff=.02*local(u,v)@(r*r)
    grad=.01*np.mean(np.diff(u,axis=1)**2/.02**2,axis=0)@((r[:-1]+.01)**2)
    return np.array([*coeff,grad*2/3,grad/3,grad/3*ratio])
def cylinder(U,h,dr):
    j=np.arange(-round(96/h)-2,round(96/h)+3)
    z=h*j
    dZ=d[j[:-1]%len(d)].T
    total=np.zeros(7)
    old=[]
    for i in range(round(96/dr)+2):
        r=np.hypot(i*dr,z)
        u,v=values(U,r)
        # Euler-Maclaurin axis correction for radial integrals.
        w=i if i else 1/12
        total[:4]+=w*local(u,v).sum(1)
        grad=np.diff(u,axis=1)**2/(2*h*h)
        total[5]+=w*c*c*grad.sum()/125
        total[6]+=w*np.einsum('ij,ij',grad,dZ)/125
        # 4th-order radial derivative, even reflection at axis.
        old.append(u)
        if i==2:old.insert(0,old[1])
        if i>=3:
            slope=(old[0]-old[4]+8*(old[3]-old[1]))/(12*dr)
            total[4]+=(i-2)*.5*c*c*(slope**2).sum()/125
            old.pop(0)
    return total*(h*dr*dr/(2*c**3))
if __name__=='__main__':
    qs={}
    for tag in ['weak','mixed']:
        Q,U=init(tag)
        print(tag,'tail reference',Q)
        for typ,F in [('sphere',lambda:sphere(U)),('08',lambda:cylinder(U,.08,2)),('04',lambda:cylinder(U,.04,2)),('04fine',lambda:cylinder(U,.04,1))]:
            a=F();qs[tag+typ]=a
            print(tag,typ,'K V2 V3 V4 G_rad Gz Gz_layered',*['%.10g'%x for x in a])
            print('Q_smooth, Q_layered, initial source, fractional EQ excess',a[:6].sum(),a[:5].sum()+a[6],2*a[1]+a[2],(a[6]-a[5])/a[:6].sum(),flush=True)
    np.savez('integrals.npz',**qs)
