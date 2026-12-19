import math as m,json
from pathlib import Path
# Static finite radial shells with the exterior monopole analytically matched
def solve(n,mu):
    h=8/n
    r=[(i+.5)*h for i in range(n)]
    weights=[4*m.pi*t*t*h*m.exp(-t*t) for t in r]
    rho=[mu*w/sum(weights) for w in weights]
    g=[0.]*n
    for it in range(100):
        inner=0;outer=sum(v*m.exp(-u)/t for t,u,v in zip(r,g,rho))
        new=[]
        for t,u,v in zip(r,g,rho):
            a=v*m.exp(-u);inner+=a;outer-=a/t
            new.append(inner/t+outer)
        residual=max(abs(a-b) for a,b in zip(new,g))
        g=new
        if residual<1e-14:break
    assert residual<1e-14
    charge=sum(v*m.exp(-u) for v,u in zip(rho,g))
    field=.5*sum((r[i]*r[i+1]/h)*(g[i]-g[i+1])**2 for i in range(n-1))+.5*r[-1]*g[-1]**2
    assert abs(2*field-sum(u*v*m.exp(-u) for u,v in zip(g,rho)))<1e-12
    return dict(n=n,mu=mu,active=charge,total=charge+field,ratio=charge/(charge+field),field=field,center=g[0],residual=residual)
rows=[solve(n,x) for x in [1e-4,.01,.1,.5] for n in [256,512,1024,2048]]
for r in rows[3::4]:print(r)
# Independently compute effect of spatially varying compact length on group motion.
# Integrate 2D continuum rays with conserved incident momentum p, unit rest mass times harmonic j
def ray(j,v,mu,step):
    L=48;b=4
    y=[-L,b,1. if not j else j*v/m.sqrt(1-v*v),0.]
    def rhs(y):
        x,z,u,w=y;r=m.hypot(x,z)
        m2=j*j*m.exp(-2*mu/r);E=m.sqrt(m2+u*u+w*w)
        return [u/E,w/E,-mu*m2*x/(E*r**3),-mu*m2*z/(E*r**3)]
    E0=m.hypot(y[2],j*m.exp(-mu/m.hypot(*y[:2])))
    while y[0]<L-1e-10:
        a=rhs(y)
        dt=min(step,(L-y[0])/a[0])
        def slope(d,f):return rhs([x+dt*f*t for x,t in zip(y,d)])
        b1=slope(a,.5);c=slope(b1,.5);d=slope(c,1)
        y=[x+dt*(a1+2*b2+2*c1+d1)/6 for x,a1,b2,c1,d1 in zip(y,a,b1,c,d)]
    err=m.hypot(*y[2:],j*m.exp(-mu/m.hypot(*y[:2])))/E0-1
    assert abs(err)<1e-9
    return dict(mode=j,v=v,step=step,angle=-m.atan2(y[3],y[2]),first=2*mu*(1-v*v)/(b*v*v)*L/m.hypot(L,b),drift=err)
rays=[ray(j,v,1e-4,h) for v in [.2,.6,.9,1] for j in ([1,3,6] if v!=1 else [0]) for h in [.1,.05]]
for t in rays[1::2]:print(t['mode'],t['v'],t['angle'],t['first'])
assert max(abs(x['angle']-y['angle']) for x,y in zip(rays[::2],rays[1::2]))<1e-10
Path('results.json').write_text(json.dumps(dict(shells=rows,rays=rays),indent=2)+'\n')
