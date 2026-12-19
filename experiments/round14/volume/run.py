"""Finite-volume susceptibility and flux tests. Python 3 standard library."""
import math as m
import json
from pathlib import Path
a=m.acosh(2)
b=m.exp(-a)
sh=m.sinh(a)
def B(n):
    return -m.expm1(-a*n)

def flux(n,R,d):
    # Total outward finite difference across the two boundaries of a slab.
    width=2*R+1
    inside=width+2*(d-1)
    assert n%12==0 and 0<inside<n
    f=2*B(n-inside)*B(width)/(sh*B(n)*B(1)**2*width)
    log_f=m.log10(f)-a*d/m.log(10)
    return dict(N=n,sites=12*n**3,R=R,sources=width**3,d=d,slab_width=inside,
        slab_screened=f*m.exp(-a*d) if log_f>-300 else None,log10_slab=log_f,
        slab_poisson=(n-inside)/n,cube_poisson=(n**3-inside**3)/n**3,cube_poisson_deficit=(inside/n)**3,
        log10_cube_upper=min(0,log_f+m.log10(3)))
def direct(n,R,d,s):
    # Independent discrete Fourier solution of the projected equation.
    H=R+d-1
    def term(j):
        k=2*m.pi*j/n
        w=2*R+1
        src=m.sin(w*k/2)/(w*m.sin(k/2))
        return 2*(m.cos(k*H)-m.cos(k*(H+1)))*src/(s+4*m.sin(k/2)**2)
    return m.fsum(term(j) for j in range(1,n))/n
def diag(n):
    k=4*m.sin(m.pi/n)**2
    return dict(N=n,sites=12*n**3,K=k,chi=1/(k+2),poisson=1/k,ratio=k/(k+2),
         zero_mode_constant=1/(2*n**3),log10_image_bound=m.log10(3/(sh*(1-b)))-a*(n-8)/m.log(10))
def torus(n,r,s):
    """Analytic sum over x momentum then complete transverse mode sums."""
    terms=[]
    modes=[(4*m.sin(m.pi*i/n)**2,1 if i in (0,n//2) else 2) for i in range(n//2+1)]
    for y,wy in modes:
        for z,wz in modes:
            h=s+y+z
            if h==0:
                terms.append((n*n-1)/(12*n)-r*(n-r)/(2*n))
            else:
                q=2*m.asinh(m.sqrt(h)/2)
                terms.append(wy*wz*(m.exp(-r*q)+m.exp(-(n-r)*q))/(2*m.sinh(q)*(-m.expm1(-n*q))))
    return m.fsum(terms)/n**2
def brute(n,r,s):
    modes=[4*m.sin(m.pi*i/n)**2 for i in range(n)]
    return m.fsum(m.cos(2*m.pi*i*r/n)/(s+x+y+z) for i,x in enumerate(modes)
        for y in modes for z in modes if s+x+y+z>0)/n**3
checks=[]
for n in (24,48,96,192):
    for R in (0,1,3,7):
        for d in (1,2,4,8):
            if 2*(R+d)>n:continue
            row=flux(n,R,d)
            for s,target in [(2,row['slab_screened']),(0,row['slab_poisson'])]:
                est=direct(n,R,d,s)
                checks.append(abs(est-target))
assert max(checks)<1e-12
test=max(abs(brute(n,r,s)-torus(n,r,s)) for n in (12,24,48) for r in (0,1,4) for s in (0,2))
assert test<1e-13
point=[]
for n in (24,48,96,192,384,768,1536):
    p=torus(n,8,0);g=torus(n,8,2)
    point.append(dict(N=n,screened=g,poisson=p,screened_scaled=32*m.pi*g,poisson_scaled=32*m.pi*p,
                      fixed_mean_shift=1/(2*n**3)))
print('checks',len(checks),max(checks),test)
print('point',[(r['N'],r['screened_scaled'],r['poisson_scaled']) for r in point])
assert abs(point[-1]['screened_scaled']-2.873e-5)<1e-8
N=12*10**26
volumes=[diag(n) for n in (24,48,96,192,1536,12*10**6,12*10**12,N)]
print('largest',volumes[-1])
assert abs(volumes[-1]['ratio']*N*N/(2*m.pi**2)-1)<1e-14
aggregate=[flux(N,R,d) for d in (1,8,32,10**6,10**20) for R in (0,1,9,10**3,10**9,10**18,10**24)]
for row in aggregate:
    if row['d'] in (8,32) and row['R'] in (0,10**3,10**18):print(row)
for d in (1,8,32):
    vals=[r['slab_screened'] for r in aggregate if r['d']==d]
    assert all(y<x for x,y in zip(vals,vals[1:]))
finite=[flux(n,0,8) for n in (24,48,96,192,1536,12*10**6,N)]
# Nonlinear finite-source test: translation-invariant transverse planes.
def nonlinear(n,R,amp,d):
    w=2*R+1
    src=[amp/w if min(j,n-j)<=R else 0. for j in range(n)]
    u=[0.]*n
    for _ in range(300):
        u=[(u[j-1]+u[(j+1)%n]+6*v+src[j]*(1+v)-v*v*(3+v))/10 for j,v in enumerate(u)]
    resid=max(abs(4*v-u[j-1]-u[(j+1)%n]-src[j]*(1+v)+v*v*(3+v)) for j,v in enumerate(u))
    sigma=amp/w
    assert min(u)>=0 and max(u)<=m.sqrt(1+sigma)-1 and resid<1e-14
    h=R+d-1
    F=2*(u[h]-u[h+1])/amp
    ref=flux(n,R,d)['slab_screened']
    bound=(1+sigma)*(1+m.sqrt(1+sigma))/2
    assert F/ref<=bound
    return dict(N=n,R=R,total_per_column=amp,d=d,ratio=F/ref,bound=bound,residual=resid)
extra=[nonlinear(192,r,amp,d) for amp in (1e-4,.01,.1) for r in (0,2,16) for d in (1,8,32)]
print('nonlinear',min(x['ratio'] for x in extra),max(x['ratio'] for x in extra),max(x['residual'] for x in extra))
out=dict(nonlinear=extra,fourier_tests=len(checks),max_slab_error=max(checks),max_torus_error=test,point=point,
        longest_modes=volumes,aggregates=aggregate,finite_slab=finite)
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
