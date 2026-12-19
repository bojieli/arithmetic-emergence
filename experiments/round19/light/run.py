"""Free noncompact gauge model on base x relative cycle. Standard Python 3."""
from itertools import product,combinations
from math import pi,tau,sin,cos,sqrt,fsum
import json,random,cmath
from pathlib import Path
pairs=list(combinations(range(4),2))
def rank(rows):
    rows=[list(r) for r in rows]; n=0
    for i in range(len(rows[0])):
        if len(rows)==n: break
        j=max(range(n,len(rows)),key=lambda j:abs(rows[j][i]))
        if abs(rows[j][i])<1e-8: continue
        rows[j],rows[n]=rows[n],rows[j]
        x=rows[n][i]; rows[n]=[v/x for v in rows[n]]
        for j in range(n+1,len(rows)):
            r=rows[j][i]
            rows[j]=[x-r*y for x,y in zip(rows[j],rows[n])]
        n+=1
    return n

def spectral(S):
    p=S[3]; h=sqrt(12/p); steps=[h,h,h,h*h]
    counts={}; maxerr=0;maxpure=0
    for k in product(*(range(l) for l in S)):
        a=[tau*x/n for x,n in zip(k,S)]
        d=[(cmath.exp(1j*t)-1)/u for t,u in zip(a,steps)]
        C=[[d[i]*(l==j)-d[j]*(l==i) for l in range(4)] for i,j in pairs]
        K=[[sum(row[i].conjugate()*row[j] for row in C) for j in range(4)] for i in range(4)]
        lam=sum((2*sin(t/2)/u)**2 for t,u in zip(a,steps))
        maxerr=max(maxerr,max(abs(K[i][j]+d[i]*d[j].conjugate()-lam*(i==j)) for i in range(4) for j in range(4)))
        maxpure=max(maxpure,max(abs(sum(x*y for x,y in zip(row,d))) for row in C))
        R=rank(C)
        assert R==(3 if any(k) else 0)
        base=rank(C[:2]+[C[3]])
        assert base==(2 if any(k[:3]) else 0)
        key=('neutral' if not k[3] else 'massive')+('_zero_base' if not any(k[:3]) else '_moving')
        counts[key]=counts.get(key,0)+1
    return dict(shape=S,momenta=sum(counts.values()),counts=counts,dispersion_residual=maxerr,pure_gauge=maxpure)

def actual(S,dt,steps):
    rng=random.Random(24017)
    pts=list(product(*(range(n) for n in S)));index={p:i for i,p in enumerate(pts)}
    h=sqrt(12/S[3]); r=[1/h,1/h,1/h,1/(h*h)]
    nb=[[index[tuple((p[i]+(i==j))%S[i] for i in range(4))] for p in pts] for j in range(4)]
    def rand():return [rng.uniform(-1,1) for p in pts]
    def field(n):return [rand() for i in range(n)]
    def diff(x,j):return [r[j]*(x[b]-v) for b,v in zip(nb[j],x)]
    def times_add(adj,y,i,s):
        for a,(b,x) in enumerate(zip(nb[i],y)):
            adj[a]-=s*r[i]*x;adj[b]+=s*r[i]*x
    def curl(A):return [[x-y for x,y in zip(diff(A[j],i),diff(A[i],j))] for i,j in pairs]
    def delta(B):
        out=[[0.]*len(pts) for j in range(4)]
        for (i,j),b in zip(pairs,B):
            times_add(out[j],b,i,1); times_add(out[i],b,j,-1)
        return out
    def gauss(V):
        out=[0.]*len(pts)
        for j,v in enumerate(V):times_add(out,v,j,1)
        return max(map(abs,out))
    def dot(U,V):return fsum(x*y for u,v in zip(U,V) for x,y in zip(u,v))
    def add(U,V,w):return [[x+w*y for x,y in zip(u,v)] for u,v in zip(U,V)]
    def error(U,V):return max(abs(x-y) for u,v in zip(U,V) for x,y in zip(u,v))
    def hol(A):return [sum(A[3][i:i+S[3]])/r[3] for i in range(0,len(pts),S[3])]
    f=rand();df=[diff(f,j) for j in range(4)]
    A=field(4);V=delta(field(6));shift=add(A,df,1)
    ferr=error(curl(A),curl(shift));werr=error([hol(A)],[hol(shift)])
    # V belongs to the previous half step
    start=None; drift=0;viol=0
    for i in range(steps+1):
        B=curl(A);F=delta(B)
        Vnew=add(V,F,-dt)
        E=dot(Vnew,V)+dot(B,B)
        if start is None:start=E
        drift=max(drift,abs(E/start-1))
        viol=max(viol,gauss(Vnew))
        A=add(A,Vnew,dt);V=Vnew
    return dict(shape=S,dt=dt,steps=steps,modified_energy_drift=drift,gauss=viol,gauge_curl=ferr,holonomy=werr,bad_longitudinal=gauss(df))

def clock(n,j,v,vec):
    p=12*n*n;h=1/n
    mass=2*n*n*sin(pi*j/p)
    m0=tau*j/12
    k=[m0*v*x/sqrt(1-v*v)/sqrt(sum(a*a for a in vec)) for x in vec]
    K=[2*n*sin(t*h/2) for t in k]
    w=sqrt(mass**2+sum(x*x for x in K))
    velocity=[n*sin(t*h)/w for t in k];speed=sqrt(sum(x*x for x in velocity))
    ratio=(w-sum(x*y for x,y in zip(velocity,k)))/mass
    q=sqrt(sum(x*x for x in K))
    longitudinal=[mass*x/(q*w) for x in K]+[-q/w]
    gauss=abs(sum(x*y for x,y in zip(K+[mass],longitudinal)))
    # Apply edge rephasing and evaluate the six independent curls
    a=[t*h for t in k]+[tau*j/p]
    phase=[cmath.exp(.5j*t) for t in a]
    A=[x*z for x,z in zip(longitudinal,phase)]
    d=[(cmath.exp(1j*t)-1)/s for t,s in zip(a,[h,h,h,h*h])]
    B=[abs(d[i]*A[l]-d[l]*A[i])**2 for i,l in pairs]
    split=abs(sum(B)-w*w)
    assert gauss<1e-11 and split<1e-9
    return dict(n=n,j=j,target=v,axis=vec,high_momentum=any(abs(t*h)>pi/2 for t in k),aliased=any(abs(t*h)>=pi for t in k),mass=mass,speed=speed,rate=ratio,rate_error=abs(ratio-sqrt(1-speed**2)),gauss=gauss,stiffness_error=split,base_electric=mass*mass/(w*w),base_curl=sum(b for b,ij in zip(B,pairs) if ij[1]<3))
modes=[spectral(s) for s in [(4,3,2,12),(5,4,3,48),(3,4,2,192)]]
checks=[actual((4,3,2,12),.125,256),actual((3,2,2,48),.04,128)]
runs=[clock(2**q,j,v,U) for q in range(8) for j in (1,2,3,6) for v in (.6,.8) for U in ([1,0,0],[0,1,0],[0,0,1],[1,2,2])]
assert all(r['modified_energy_drift']<1e-12 and r['gauss']<1e-10 and r['bad_longitudinal']>1 for r in checks)
print(modes,checks)
for v in [.6,.8]:
    for n in [1,4,16,64,128]:
        cut=[r for r in runs if r['n']==n and r['target']==v]
        print(v,n,max(r['rate_error'] for r in cut),max(abs(r['speed']-v) for r in cut))
# nonunit coefficient eta multiplies mixed plaquette squares. Base x with real momentum Q.
def control(eta,M,Q):
    # transverse pair and normalized physical longitudinal eigenvalues from quadratic form
    return dict(eta=eta,M=M,Q=Q,transverse=Q*Q+eta*M*M,longitudinal=eta*(Q*Q+M*M),bad_clip_gauss=M*Q/sqrt(M*M+Q*Q) if M else 0)
controls=[control(c,m,1) for c in (0,.5,1,2) for m in (0,1)]
def reflection(p):
    # Zero base momentum is excluded in this count. Even vertices and odd oriented edges.
    Rv=[[(i==j)-(j==(-i)%p) for j in range(p)] for i in range(p)]
    Re=[[(i==j)+(j==(-i-1)%p) for j in range(p)] for i in range(p)]
    nv=p-rank(Rv);ne=p-rank(Re)
    assert nv==1+p//2 and ne==p//2
    err=0
    for l in range(p//2+1):
        v=[cos(tau*l*i/p) for i in range(p)]
        D=[v[(i+1)%p]-v[i] for i in range(p)]
        err=max(err,max(abs(D[i]+D[-1-i]) for i in range(p)))
        assert abs(sum(D))<1e-10
        if l:
            assert sum(x*x for x in D)>1e-10
    return dict(p=p,even=nv,odd=ne,photon=2,massive=3*ne,physical=2*nv+ne,mixed_reflection_error=err)
folded=[reflection(p) for p in (12,48,192)]
print(folded)
Path('results.json').write_text(json.dumps(dict(modes=modes,checks=checks,clocks=runs,controls=controls,reflection=folded),indent=2)+'\n')
