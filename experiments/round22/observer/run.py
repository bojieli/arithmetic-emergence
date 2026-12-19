"""Boosted slices and fluxes for a Gaussian field. Python 3.10+ standard library."""
from pathlib import Path
import math as m,json,functools
a=.1
root=m.sqrt(a)
# Measure total energies per unit compact length divided by C.
C=(m.pi/a)**1.5
def dot(x,y):return (x.conjugate()*y).real
def sq(x):return dot(x,x)
def simpson(seq,step):
    return step/3*m.fsum(x*(1 if i==0 or i==len(seq)-1 else 2 if i%2==0 else 4) for i,x in enumerate(seq))
@functools.lru_cache(None)
def trajectory(r,breath,sub):
    k=m.tau*r/12;om=m.sqrt(1+3*a+k*k)
    def f(z):return -(om**2-a*m.log(sq(z)))*z
    h=1/sub
    A=1+0j;B=complex(.2,.73*om) if breath else 1j*om
    table=[(A,B,0.)]
    # Store primitive of |A|^2 using RK4 stages. The primitive of reduced
    # longitudinal pressure follows analytically from Re(A*B).
    def extend(t):
        x,v,S=t
        q=f(x);y=x+h*v/2;w=v+h*q/2
        z=x+h*w/2;u=v+h*f(y)/2
        e=x+h*u;b=v+h*f(z)
        return x+h*(v+2*w+2*u+b)/6,v+h*(q+2*f(y)+2*f(z)+f(e))/6,S+h*(sq(x)+2*sq(y)+2*sq(z)+sq(e))/6
    for _ in range(22*sub):table.append(extend(table[-1]))
    neg=[table[0]];h=-h
    for _ in range(22*sub):neg.append(extend(neg[-1]))
    table=list(reversed(neg[1:]))+table;h=-h
    def energy(x,v):return .5*(sq(v)+(om**2+a-a*m.log(sq(x)))*sq(x))
    E=energy(A,B)
    drift=max(abs(energy(x,v)/E-1) for x,v,_ in table)
    def get(t):
        u=t*sub;j=m.floor(u);u-=j;j+=22*sub
        x,v,S=table[j];y,w,U=table[j+1]
        c=u*u*(3-2*u);d=u*(u-1)**2*h;e=u*u*(u-1)*h
        return (x+(y-x)*c+d*v+e*w,v+(w-v)*c+d*f(x)+e*f(y),
                S+(U-S)*c+d*sq(x)+e*sq(y))
    return get,E,drift
def experiment(r,v,t0,L,R,breath,n,sub):
    g=1/m.sqrt(1-v*v);k=m.tau*r/12
    get,E,drift=trajectory(r,breath,sub)
    X=L/root;Y=R/root;h=2*X/n
    A,B,I=get(t0)
    # Integrals over the transverse disk of exp(-a rho²), and rho² times that.
    M=m.pi/a*(1-m.exp(-R*R))
    Z=m.pi/a**2*(1-(1+R*R)*m.exp(-R*R))
    def disk(x,t):
        z,w,S=get(t);U=sq(z);D=dot(z,w);F=m.exp(-a*x*x)/C
        pot=(1+k*k+a-a*m.log(U))*U
        P=F*((sq(w)-pot)*M/2-a*a*Z*U)
        J=F*a*x*M*D
        # Direct boosted derivatives at lab time t_lab=g*t0.
        dt=g*(w+v*a*x*z);dx=-g*(a*x*z+v*w)
        e=F*(M*(sq(dt)+sq(dx)+pot)/2+a*a*(M*x*x/2+Z)*U)
        p=-F*M*dot(dt,dx)
        rest=F*(M*(sq(w)+pot)/2+a*a*(M*x*x+Z)*U)
        internal=-F*M*k*dot(dt,1j*z)
        return e,p,rest,P,J,internal
    def column(x):
        t=t0-v*x
        e,p,_,_,_,internal=disk(x,t)
        _,_,rest,P0,_,_=disk(x,t0)
        z,_,S=get(t)
        side=2*m.pi*Y*Y*a*m.exp(-a*(x*x+Y*Y))/C
        return e/g,p/g,rest,P0,side*(sq(z)-sq(A))/2,side*a*x*(S-I),internal/g
    points=[column(h*j-X) for j in range(n+1)]
    labE,labP,restE,restP,sideE,sideP,Ps=[simpson(b,h) for b in zip(*points)]
    endE=endP=0
    for sign in (-1,1):
        x=sign*X
        z,w,S=get(t0-v*x);F=m.exp(-a*x*x)/C
        endE+=sign*F*a*x*M*(sq(z)-sq(A))/2
        # p = W [dot(D)/2 + (a-a^2 rho^2)|A|²], where D=Re(A* A').
        endP+=sign*F*(M*(dot(z,w)-dot(A,B))/2+(a*M-a*a*Z)*(S-I))
    predE=g*(restE-endE-sideE-v*(endP+sideP))
    predP=g*(v*(restE-endE-sideE)-endP-sideP)
    return dict(harmonic=r,v=v,rest_time=t0,breathing=breath,half_length=L,radius=R,intervals=n,sub=sub,
                energy_drift=drift,whole_E=E,restE=restE,labE=labE,labP=labP,labPs=Ps,
                integrated_pressure=restP,rest_fraction=restE/E,
                energy_bias=labE/(g*restE)-1,momentum_bias=labP/(g*v*restE)-1,
                stress_only_energy_bias=(restE+v*v*restP)/restE-1,
                endE=endE,endP=endP,sideE=sideE,sideP=sideP,
                flux_error=max(abs(labE-predE),abs(labP-predP))/(g*restE),
                internal_error=abs(Ps+k*dot(B,1j*A))/E)
runs=[]
for r in (0,1,3):
    for v in (.3,.8):
        for breath in (False,True):
            for t in ((0.,1.7,4.2) if breath else (0.,)):
                for L,R in ((1,1),(6,1),(1,6),(2,2),(6,6)):
                    runs.append(experiment(r,v,t,L,R,breath,1024,256))
extras=[experiment(1,.8,1.7,1,1,True,n,s) for n,s in ((64,128),(128,128),(256,128),(1024,128),(1024,512))]
allfield=[x for x in runs if x['radius']==x['half_length']==6]
print('whole',[(k,max(abs(x[k]) for x in allfield)) for k in ('energy_bias','momentum_bias','internal_error','stress_only_energy_bias','energy_drift')])
print('flux',max(x['flux_error'] for x in runs))
print('extras',[(x['energy_bias'],x['momentum_bias'],x['flux_error']) for x in extras])
for x in runs:
    if x['harmonic']==1 and x['v']==.8 and x['rest_time'] in (0.,1.7):
        print('control',*(round(x[k],7) for k in ('breathing','rest_time','half_length','radius','rest_fraction','energy_bias','momentum_bias','stress_only_energy_bias','endE','endP','sideE','sideP')))
for row in runs:
    assert row['flux_error']<2e-11
    if not row['breathing']:
        assert abs(row['stress_only_energy_bias']-row['energy_bias'])<3e-11
for row in allfield:
    assert max(abs(row[k]) for k in ['momentum_bias','energy_bias','internal_error'])<2e-11
assert max(abs(row['stress_only_energy_bias']) for row in allfield)>.22
assert abs(extras[-1]['energy_bias']-extras[-2]['energy_bias'])<5e-11
assert abs(extras[-1]['momentum_bias']-extras[-2]['momentum_bias'])<5e-11
Path('results.json').write_text(json.dumps(dict(runs=runs,convergence=extras),indent=2)+'\n')
