"""Python 3.9+, no dependencies. Run from any directory."""
import random, cmath, json
from pathlib import Path
from math import tau, pi, atan, tan, sin, sqrt, erf, remainder
def wrap(x): return remainder(x,tau)
def u(x): return cmath.exp(1j*x)
rng=random.Random(17877)
seams=[]
for p in (12,48,192,768):
    err=0
    for trial in range(200):
        N=rng.randrange(6,42)
        phi=[rng.uniform(-pi,pi) for _ in range(N)]
        t=[rng.randrange(p) for _ in range(N)]
        g=[rng.uniform(-pi,pi) for _ in range(N)]
        b=[rng.randrange(p) for _ in range(N)]
        Phi=sum(phi)
        S=tau*(sum(t)%p)/p
        def read(q,r):
            z=rng.randrange(p)
            v=u(tau*r*z/p)
            for j in range(N):
                k=(j+1)%N
                z=(z+t[j]+b[k]-b[j])%p
                v*=u(q*(phi[j]+g[k]-g[j]))
            return v/u(tau*r*z/p)
        for q,r in [(1,0),(0,1),(1,1),(-1,-1),(2,2),(1,-1),(-3,2)]:
            err=max(err,abs(read(q,r)-u(q*Phi-r*S)))
        err=max(err,abs(read(1,0)/read(1,1)-u(S)))
    aliases={}
    for pair in [((1,1),(2,2)),((1,1),(1,-1)),((1,0),(1,1)),((1,1),(0,1))]:
        aliases[str(pair)]=sum(all((q*pair[0][1]*d-r*d)%p==0 for q,r in pair)
                               for d in range(p))  # first q=1 forces flux change r_first*d
    sigma=.02
    trials=30000
    hits=0
    sq=0
    for _ in range(trials):
        Phi=rng.uniform(-pi,pi)
        t=rng.randrange(p)
        a=wrap(Phi+rng.gauss(0,sigma))
        b=wrap(Phi-t*tau/p+rng.gauss(0,sigma))
        hits+=round((a-b)*p/tau)%p==t
        sq+=wrap(a-b-t*tau/p)**2
    predicted=erf(pi/(2*sigma*p))
    assert err<1e-11 and abs(hits/trials-predicted)<.01
    seams.append(dict(p=p,link_error=err,aliases_including_true_solution=aliases,correct=hits/trials,predicted=predicted,rms=sqrt(sq/trials)))
mixed=[]
for n in (2,4,8,16,32,64,128):
    h=1/n
    rho=.5
    def J(r): return sin(tau*r*h*h/12)/h**2
    def th(r): return atan(rho*h*J(r))
    def observe(L,Phi,r,sign):
        N=L*n
        C=4*sin(pi*r*h*h/12)**2/h**4
        R=sqrt(1+(rho*h*J(r))**2)
        F=1+C-2*rho**2*J(r)**2/(1+R)
        def distance(beta):
            hop=(1+1j*sign*rho*h*J(r))*u(-(Phi+beta)/N)
            low=min(1+C+2*(1-(hop*u(tau*j/N)).real)/h**2 for j in range(N))
            from math import asin
            return 2*N*asin(.5*h*sqrt(max(0,low-F)/R))
        from math import cos,atan2
        return atan2(-cos(distance(pi/2)),cos(distance(0)))
    signals=[]
    err=0
    for L,Phi in [(25,.37),(26,-.91)]:
        N=L*n
        alt=Phi-2*N*th(1)
        a,b=observe(L,Phi,0,1),observe(L,Phi,1,1)
        alt_a,alt_b=observe(L,alt,0,-1),observe(L,alt,1,-1)
        err=max(err,abs(wrap(a-Phi)),abs(wrap(b-Phi+N*th(1))),abs(wrap(b-alt_b)),abs(wrap(alt_a-alt)))
        signals.append(wrap(a-b))
        if L==25:
            gap=abs(wrap(a-alt_a))
            second=abs(wrap(2*N*(th(2)-2*th(1))))
            hoperr=abs((1+1j*rho*h*J(1))*u(-Phi/N)-(1-1j*rho*h*J(1))*u(-alt/N))
    fit=tan(wrap(signals[1]-signals[0])/n)/(h*J(1))
    assert hoperr<1e-14 and err<1e-6 and abs(fit-rho)<1e-6
    mixed.append(dict(n=n,hop_error=hoperr,spectral_phase_error=err,rho_fit=fit,gap_10=gap,gap_22=second))
out=dict(seed=17877,phase_sigma=.02,trials_per_p=trials,seams=seams,mixed=mixed)
Path(__file__).with_name("results.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out))
