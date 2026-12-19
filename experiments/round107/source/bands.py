"""Exploratory Floquet normalization outside compact packet tests."""
from run import *
def row(r,q,dual=False):
    speed,re,im,*cell=design(r,q)
    l=K*(4-2-cell[1]-cell[4])+lam(q)
    if dual:l=C-l
    def step(a,b,k):return (2+.04*(fp(k)-l))*a-b
    def cycle(a,b):
        for k in range(4):a,b=step(a,b,k),a
        return a,b
    a,c=cycle(1.,0.)
    b,d=cycle(0.,1.)
    theta=math.acos((a+d)/2)
    v,p=1,(complex(cos(theta),-sin(theta))-a)/b
    if not dual:assert abs(p-complex(re,im))<1e-10
    source=kin=pot=sp=check=0
    for k in range(4):
        u=step(v,p,k)
        check+=.5*((l-fp(k))-.04/8*(l-fp(k))**2)*abs(v)**2
        source+=.5*.001*l*abs(v)**2*e[k]
        kin+=.25*abs((u-p)/.4)**2
        pot-=.25*fp(k)*abs(v)**2
        sp+=.25*l*abs(v)**2
        v,p=u,v
    assert abs(check-kin-pot-sp)<1e-10
    return dict(r=r,q=q,dual=dual,l=l,phase=theta,response=source/(kin+pot+sp),
                kinetic=kin/4,onsite=pot/4,gradient=sp/4)
rows=[row(r,q,d) for d in (False,True) for r in (1,2) for q in (0,.12,.2,pi/5,pi)]
(root/'bands.json').write_text(json.dumps(rows,indent=2)+'\n')
for z in rows:print(z['r'],z['q'],z['dual'],z['l'],z['response'])
