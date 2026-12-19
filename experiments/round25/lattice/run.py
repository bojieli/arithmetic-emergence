"""Matched staggered derivative and local bilinear KG stress. Python 3."""
from pathlib import Path
from itertools import product
from statistics import median
from cmath import exp
import math as m
import json, random

rng = random.Random(25071)
g=(1,-1,-1,-1)
D=range(4)
I=range(3)
def dot(x,y):return sum(g[i]*x[i]*y[i] for i in D)
def norm(x):return m.sqrt(sum(abs(u)**2 for u in x))
def size(T):return norm([x for row in T for x in row])
def diff(T,S):return size([[x-y for x,y in zip(u,v)] for u,v in zip(T,S)])
def hat(p,h):return [2*m.sin(h*x/2)/h for x in p]
def central(p,h):return [m.sin(h*x)/h for x in p]
def E(p,h,mass):return m.hypot(mass,*hat(p,h))
def vertex(s,k):
    return [[2*s[i]*s[j]-.5*(k[i]*k[j]-(i==j)*g[i]*dot(k,k)) for j in D] for i in D]
def exact(p,r,h,mass):
    P,R=E(p,h,mass),E(r,h,mass)
    q=[x-y for x,y in zip(p,r)]
    k=[P-R]+hat(q,h)
    s=[(P+R)/2]+central([(x+y)/2 for x,y in zip(p,r)],h)
    return vertex(s,k),k,s
def ward(T,k):
    # Worst absolute coupling to k_mu xi_nu + xi_mu k_nu
    # for Euclidean unit xi, divided by 2 |k| |T|.
    return norm([dot(k,row) for row in T])/(norm(k)*size(T))
def exchange(T,k):
    # Self exchange with an adjustable longitudinal term.
    # Return k^2 times the two amplitudes divided by ||T||^2.
    k2=dot(k,k)
    tr=sum(g[i]*T[i][i] for i in D)
    base=sum(g[i]*g[j]*T[i][j]**2 for i in D for j in D)-.5*tr**2
    # By symmetry of T all four permutations give the same contraction.
    extra=sum(g[i]*T[i][j]*g[j]*k[j]*T[i][l]*g[l]*k[l]
              for i in D for j in D for l in D)/k2
    n=size(T)**2
    return base/n,(base+extra)/n
def gauge_change(T,k):
    a,b=exchange(T,k)
    return abs(a-b)
def naive(P,R,mass):
    return [[P[i]*R[j]+P[j]*R[i]-(i==j)*g[i]*(dot(P,R)-mass**2) for j in D] for i in D]
def sweep(pairs,h,mass):
    rows=[]
    for p,r in pairs:
        T,k,s=exact(p,r,h,mass)
        P,R=E(p,h,mass),E(r,h,mass)
        q=[x-y for x,y in zip(p,r)]
        assert dot(k,k)<0
        same=vertex(s,[0]*4)
        U=naive([P]+central(p,h),[R]+central(r,h),mass)
        V=naive([P]+hat(p,h),[R]+hat(r,h),mass)
        C=naive([m.hypot(mass,*p)]+p,[m.hypot(mass,*r)]+r,mass)
        assert abs(dot(k,s)) < 1e-10
        rows.append(dict(matched=ward(T,k),without_improvement=ward(same,k),
            exchange_matched=gauge_change(T,k),exchange_centered=gauge_change(U,k),
            centered_vertex=ward(U,k),individual_hat_vertex=ward(V,k),
            centered_divergence=ward(T,[P-R]+central(q,h)),
            continuum_divergence=ward(T,[P-R]+q),
            relative_tensor_error=diff(T,C)/size(C),
            relative_shifts_from_improvement=diff(T,same)/size(T),
            relative_null_gap=-dot(k,k)/norm(k)**2))
    return {name:dict(median=median(v),minimum=min(v),maximum=max(v))
            for name in rows[0] for v in [[x[name] for x in rows]]}
# Real space. T_ij is evaluated on the plaquette (+i,+j) rooted at n
# when i != j, T_ii and T_00 at n, T_0i on the (+i) edge.
def lattice(N,h,mass,wave=None):
    sites=list(product(range(N),repeat=3))
    def shift(n,i,d=1):return tuple((x+d*(i==j))%N for j,x in enumerate(n))
    def delta(f,n):
        return sum(f[shift(n,i)]+f[shift(n,i,-1)]-2*f[n] for i in I)/h**2
    def init(j):
        if wave:
            p=wave[j]
            w=(-1)**j * E(p,h,mass)
            A={n:exp(1j*(-1)**j*h*sum(u*v for u,v in zip(p,n))) for n in sites}
            V={n:-1j*w*A[n] for n in sites}
        else:
            A={n:rng.uniform(-1,1) for n in sites}
            V={n:rng.uniform(-1,1) for n in sites}
        return A,V,{n:delta(A,n)-mass**2*A[n] for n in sites}
    A,V,X=init(0)
    B,W,Y=init(1)
    F={n:A[n]*B[n] for n in sites}
    def energy(A,V,B,W,n):
        return V[n]*W[n]+mass**2*A[n]*B[n]+sum((A[t]-A[n])*(B[t]-B[n])
            for i in I for t in (shift(n,i),shift(n,i,-1)))/(2*h**2)
    def flux(A,V,B,W,n,i):
        t=shift(n,i)
        return -((A[t]-A[n])*(W[t]+W[n])+(B[t]-B[n])*(V[t]+V[n]))/(2*h)
    def stress(n,i,j):
        u=shift(n,i)
        if i==j:
            v=shift(n,i,-1)
            return (2*F[n]-A[u]*B[v]-A[v]*B[u]+F[u]+F[v]-2*F[n])/(2*h**2)+(
                X[n]*B[n]+A[n]*Y[n]+2*V[n]*W[n]-delta(F,n))/2
        v=shift(n,j)
        w=shift(u,j)
        return (A[u]*B[v]+A[v]*B[u]-A[w]*B[n]-A[n]*B[w]+F[w]-F[u]-F[v]+F[n])/(2*h**2)
    e=0
    for n in sites:
        de=energy(V,X,B,W,n)+energy(A,V,W,Y,n)
        div=sum(flux(A,V,B,W,n,i)-flux(A,V,B,W,shift(n,i,-1),i) for i in I)/h
        e=max(e,abs(de+div))
        for i in I:
            dj=flux(V,X,B,W,n,i)+flux(A,V,W,Y,n,i)
            divj=(stress(shift(n,i),i,i)-stress(n,i,i)+sum(stress(n,i,j)-stress(shift(n,j,-1),i,j)
                   for j in I if j!=i))/h
            e=max(e,abs(dj+divj))
    out=dict(max_pointwise_divergence=e)
    if wave:
        T=exact(*wave,h,mass)[0]
        q=[(x-y)*h for x,y in zip(*wave)]
        z=(0,0,0)
        err=abs(energy(A,V,B,W,z)-T[0][0])
        for i in I:
            err=max(err,abs(flux(A,V,B,W,z,i)-T[0][i+1]*exp(.5j*q[i])))
            for j in I:
                err=max(err,abs(stress(z,i,j)-T[i+1][j+1]*exp(.5j*(q[i]+q[j])*(i!=j))))
        out['max_stencil_symbol_difference']=err
        assert err<1e-10
    assert e<1e-10
    return out
def pairs(count,limit):
    def draw():return [rng.uniform(-limit,limit) for _ in I]
    return [(draw(),draw()) for _ in range(count)]
mass=.6
fixed=pairs(512,1.2)
sweeps={str(h):sweep(fixed,h,mass) for h in (1.,.5,.25,.125,.0625,.03125)}
uv=sweep(pairs(1024,m.pi),1.,mass)
for row in [*sweeps.values(),uv]:
    assert max(row[n]['maximum'] for n in ('matched','without_improvement','exchange_matched'))<1e-11
assert uv['centered_vertex']['median']>.01
N=7
h=.7
wave=[[2*m.pi*j/(N*h) for j in ints] for ints in [(3,-3,1),(-2,3,1)]]
res=dict(seed=25071,mass=mass,refinement=sweeps,full_zone=uv,
         random_periodic=lattice(N,h,mass),periodic_beat=lattice(N,h,mass,wave))
print(json.dumps({n:res[n] for n in ('full_zone','random_periodic','periodic_beat')},indent=2))
for h,v in sweeps.items():print(h, {k:float('%.4g'%x['median']) for k,x in v.items()})
Path(__file__).with_name('results.json').write_text(json.dumps(res,indent=2)+'\n')
