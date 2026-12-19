"""Continuous time, periodic nearest-neighbor lattice, mass squared one."""
import json, math as m, random
from pathlib import Path
from itertools import product
from statistics import fmean
rng=random.Random(26057)
alpha=.1

def dot(x,y):
    return (x.conjugate()*y).real

def sq(x):
    return dot(x,x)

def V(x,a):
    return .5*sq(x)*(1+a-a*m.log(sq(x))) if x else 0.

def F(x,a):
    return x*(1-a*m.log(sq(x))) if x else 0.

def predicted(x,y,h,a):
    return (.5*dot(y-x,F(x,a)+F(y,a))-(V(y,a)-V(x,a)))/h

def check(N,h,a,constant=False):
    axes=range(3)
    sites=list(product(range(N),repeat=3))
    def move(n,i,d=1):
        return tuple((t+d*(i==j))%N for j,t in enumerate(n))
    def draw():
        return complex(rng.uniform(-1,1),rng.uniform(-1,1))
    u={n:(1j)**rng.randrange(4) if constant else draw() for n in sites}
    if not constant:
        u[sites[0]]=0j
    v={n:draw() for n in sites}
    neighbors={n:[move(n,i,d) for i in axes for d in (-1,1)] for n in sites}
    b={n:sum(u[t]-u[n] for t in neighbors[n])/h**2-F(u[n],a) for n in sites}
    def flux(n,i):
        t=move(n,i)
        return -dot(u[t]-u[n],v[t]+v[n])/(2*h)
    def pressure(n,i):
        return (.5*sq(v[n])-V(u[n],a)+(sq(u[move(n,i)]-u[move(n,i,-1)])-
            sum(sq(u[t]-u[n]) for t in neighbors[n]))/(4*h**2))
    def shear(n,i,j):
        return (sq(u[move(move(n,i),j)]-u[n])-sq(u[move(n,i)]-u[move(n,j)]))/(4*h**2)
    err=power=res=0
    integ=[0.]*3
    for n in sites:
        rate=dot(v[n],b[n]+F(u[n],a))+sum(dot(u[t]-u[n],v[t]-v[n])
            for t in neighbors[n])/(2*h**2)
        power=max(power,abs(rate+sum(flux(n,i)-flux(move(n,i,-1),i) for i in axes)/h))
        for i in axes:
            t=move(n,i)
            dj=-(dot(v[t]-v[n],v[t]+v[n])+dot(u[t]-u[n],b[t]+b[n]))/(2*h)
            div=(pressure(t,i)-pressure(n,i)+sum(shear(n,i,j)-shear(move(n,j,-1),i,j)
                for j in axes if i!=j))/h
            err=max(err,abs(dj+div-predicted(u[n],u[t],h,a)))
            res=max(res,abs(dj+div))
            integ[i]+=dj*h**3
    assert max(power,err)<1e-10
    if constant or a==0:
        assert res<1e-10
    return dict(max_energy_residual=power,max_momentum_residual=res,max_formula_error=err,
                integrated_momentum_rate=integ)

def one_dim(u,h):
    defects=[predicted(x,y,h,alpha) for x,y in zip(u,u[1:]+u[:1])]
    grad=m.fsum(sq(y-x) for x,y in zip(u,u[1:]+u[:1]))/(2*h)
    l1=h*m.fsum(abs(z) for z in defects)
    assert l1<=5*alpha*h*grad+1e-11
    return dict(l1=l1,gradient_energy=grad,peak=max(map(abs,defects)),rms=m.sqrt(fmean(x*x for x in defects)),
        integrated=m.fsum(defects)*h,scaled_rms=h*m.sqrt(fmean(x*x for x in defects)))

def profile(x):
    return 1+.42*m.sin(x)+.15*m.sin(2*x+.23)+.16j*m.cos(3*x+.2)

def sweep(shape):
    out=[]
    for j in range(5,13):
        N=2**j
        h=2*m.pi/N
        if shape=='smooth':
            u=[profile(i*h) for i in range(N)]
        elif shape=='nodes':
            u=[m.sin(i*h) if i%(N//2) else 0. for i in range(N)]
        elif shape=='cutoff':
            u=[profile((i%8)*m.pi/4) for i in range(N)]
        elif shape=='bounded_cutoff':
            u=[h*profile((i%8)*m.pi/4) for i in range(N)]
        elif shape=='constant_modulus':
            u=[(1j)**(i%4) for i in range(N)]
        stats=one_dim(u,h)
        if out and stats['rms']:
            for k in ('peak','rms'):
                stats[k+'_order']=m.log2(out[-1][k]/stats[k])
        out.append(dict(N=N,**stats))
    return out

def dynamics(steps):
    # Unit spacing and periodicity three. RK4 in time.
    def deriv(y):
        u,v=y[:3],y[3:]
        return v+[u[i-1]+u[(i+1)%3]-2*x-F(x,alpha) for i,x in enumerate(u)]
    def energy(y):
        return sum(.5*y[i+3]**2+V(y[i],alpha)+.5*(y[(i+1)%3]-y[i])**2 for i in range(3))
    def momentum(y):
        return -.5*sum((y[(i+1)%3]-y[i])*(y[(i+1)%3+3]+y[i+3]) for i in range(3))
    def advance(y,k,h):
        return [x+h*v for x,v in zip(y,k)]
    y=[0.,1.,2.,0.,0.,0.]
    e0=energy(y)
    dt=.4/steps
    for i in range(steps):
        a=deriv(y)
        b=deriv(advance(y,a,dt/2))
        c=deriv(advance(y,b,dt/2))
        d=deriv(advance(y,c,dt))
        y=advance(y,[sum([A,2*B,2*C,D])/6 for A,B,C,D in zip(a,b,c,d)],dt)
    return dict(steps=steps,energy_change=energy(y)-e0,final_P=momentum(y))

res=dict(seed=26057,three_d=check(7,.7,alpha),linear=check(7,.7,0.),
    constant=check(7,.7,alpha,True),three_site=one_dim([0.,1.,2.],1.),
    evolution=[dynamics(i) for i in (25,50,100,200,400,800)],
    profiles={s:sweep(s) for s in ('smooth','nodes','cutoff','bounded_cutoff','constant_modulus')})
assert abs(res['three_site']['integrated']-alpha*m.log(4))<1e-14
assert abs(res['evolution'][-1]['final_P']-res['evolution'][-2]['final_P'])<1e-9
assert abs(res['profiles']['smooth'][-1]['rms_order']-2)<.01
assert abs(res['profiles']['nodes'][-1]['rms_order']-1.5)<.01
assert abs(res['profiles']['cutoff'][-1]['rms_order']+1)<.01
assert abs(res['profiles']['bounded_cutoff'][-1]['rms_order']-1)<.01
Path(__file__).with_name('results.json').write_text(json.dumps(res,indent=2)+'\n')
for k,v in res.items():
    if k=='profiles':
        for name,x in v.items():print(name,x[0],x[-1])
    else:print(k,v)
