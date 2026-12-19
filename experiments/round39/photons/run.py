"""Standard-library Python 3. All quantities in joint graph units."""
from math import sin,cos,exp,log,sqrt,asinh,asin,pi,tau,atan2
from pathlib import Path
import json
dt=.2
def wave(L,d,A,kind):
    # Exact reduction of the central-neutral sector with phase x or x+y+w.
    t=[tau*(j+.1234)/L for j in range(L)]
    c=[cos(x) for x in t]
    h=[cos(3*x) for x in t]
    def project(u,v):return 2*sum(a*b for a,b in zip(u,v))/L
    old=u=[A*x for x in c]
    freq=[]
    prev=A
    leakage=0
    for i in range(1,401):
        def force(x):
            if kind=='massless':return 0.
            if kind=='massive':return -x
            return x*(-1+.2*log(abs(x))) if x else 0.
        old,u=u,[2*x-y+dt*dt*(d*(b+a-2*x)+force(x)) for x,y,b,a in zip(u,old,u[-1:]+u[:-1],u[1:]+u[:1])]
        val=project(u,c)
        if i==1:
            stiffness=(1-val/A)/dt**2
            third=project(u,h)/A
        if prev>0 and val<=0:freq.append(dt*(i-1+prev/(prev-val)))
        if i<=60:leakage=max(leakage,abs(project(u,h)/A))
        prev=val
    k=tau/L*sqrt(d)
    lam=d*4*sin(pi/L)**2
    expected=lam+(0 if kind=='massless' else 1 if kind=='massive' else 1-.1*(2*log(A)+1-2*log(2)))
    return dict(L=L,d=d,A=A,kind=kind,k=k,stiffness=stiffness,radial=stiffness-lam,expected=expected,
                third_step=third,third_max60=leakage,crossings=len(freq),
                first_period_frequency=tau/(freq[1]-freq[0]) if len(freq)>=2 else None,
                omega0=2*asin(.5*dt*sqrt(stiffness))/dt,
                omega_over_k=2*asin(.5*dt*sqrt(stiffness))/dt/k)
def jacobi(H):
    n=len(H)
    for _ in range(1000):
        mag,i,j=max((abs(H[i][j]),i,j) for i in range(n) for j in range(i+1,n))
        if mag<1e-14:break
        a,b,h=H[i][i],H[j][j],H[i][j]
        theta=.5*atan2(2*h,b-a)
        s,c=sin(theta),cos(theta)
        for l in range(n):
            if l not in (i,j):
                u,v=H[i][l],H[j][l]
                H[i][l]=H[l][i]=c*u-s*v
                H[j][l]=H[l][j]=s*u+c*v
        H[i][i],H[j][j],H[i][j],H[j][i]=a*c*c+b*s*s-2*h*s*c,b*c*c+a*s*s+2*h*s*c,0,0
    return sorted(H[i][i] for i in range(n))
def magnetic(m,p,r):
    # y and z Fourier transform, minimum at w momentum 0.
    def block(l):
        H=[[0.]*m for x in range(m)]
        for x in range(m):
            H[x][x]=4-2*cos(tau*(l/m+r*x/p))
            H[x][(x+1)%m]=H[x][x-1]=-1.
        return jacobi(H)
    spec=[v for l in range(m) for v in block(l)]
    return dict(m=m,p=p,r=r,lower=.5*sin(pi*r/p)**2,minimum=min(spec),multiplicity=sum(abs(v-min(spec))<1e-9 for v in spec))
def speed(L,d):
    k=2*pi/L
    Q=4*d*sin(k/2)**2
    def vel(m2):
        return sqrt(d)*sin(k)/sqrt((Q+m2)*(1-dt*dt*(Q+m2)/4))
    return dict(L=L,d=d,gapless=vel(0),massive=vel(1))
def instability():
    # Exact invariant line through a nonzero stationary state.
    q=old=1.+1e-7
    records=[]
    for i in range(121):
        if i in [0,20,40,80,120]:
            records.append(dict(t=i*dt,offset=q-1))
        old,q=q,2*q-old+dt**2*.2*q*log(abs(q))
    return dict(growth=2*asinh(.5*dt*sqrt(.2))/dt,trace=records)
def norm(x):return sqrt(sum(v*v for v in x))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def cross(x,y):return [x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3)]
def unit(x):return [v/norm(x) for v in x]
def polarization(L,q):
    # Mid-edge Fourier convention gives a real lattice momentum.
    k=[2*sin(pi*j/L) for j in q]
    def proj(x):return [v-z*dot(x,k)/dot(k,k) for v,z in zip(x,k)]
    axes=[[float(i==j) for i in range(3)] for j in range(3)]
    a=unit(max([proj(v) for v in axes],key=norm))
    b=cross(unit(k),a)
    residual=norm(proj(unit(k)))
    modes=[norm(proj(v)) for v in (a,b)]
    assert residual<1e-12 and min(modes)>1-1e-12
    return dict(L=L,q=q,transverse_from_gradient=residual,transverse_from_vectors=modes,
                divergence=max(abs(dot(k,v)) for v in (a,b)),dot=dot(a,b))
def orbit4():
    # In scaled coordinates u=A f, log A^2 is exact even for tiny A.
    logA=(1-2/dt**2)/.2
    now=old=1.
    seq=[]
    for _ in range(8):
        old,now=now,2*now-old+dt*dt*now*(-1+.2*(log(abs(now))+logA))
        seq.append(now)
    assert max(abs(x-y) for x,y in zip(seq,[-1,-1,1,1]*2))<1e-12
    mu=2/dt**2-.2
    freq=lambda lam:2/dt*asin(dt/2*sqrt(lam+mu))
    return dict(log_amplitude=logA,scaled_history=seq,maximum_stiffness=mu+12,
                gap_after_folding=pi/(2*dt)-freq(0),frequency=freq(0))
waves=[wave(n,d,A,'joint') for n in (10,20,40,80,160) for d in (1,3) for A in (1,.01,1e-6)]
controls=[wave(n,d,1,kind) for n in (10,20,40,80,160) for d in (1,3) for kind in ('massless','massive')]
levels=[magnetic(10,5,r) for r in range(5)]
speeds=[speed(n,d) for n in (10,20,40,80,160) for d in (1,3)]
linearization=[dict(A=10.**(-k),m2=1+.2*k*log(10)) for k in [0,2,6,12,24,60,120,215,216]]
assert all(abs(w['stiffness']-w['expected'])<1.e-11 and abs(w['third_step'])<1e-13 for w in controls)
assert all(abs(w['third_step']-.002)<1.e-7 and abs(w['expected']-w['stiffness'])<1e-6 for w in waves if w['L']==160)
assert all(v['minimum']>v['lower']-1e-10 for v in levels)
assert abs(levels[0]['minimum'])<1e-12 and levels[0]['multiplicity']==1
for x in [levels,instability(),waves[-6:],controls[-4:],speeds[-2:]]:print(x,flush=True)
out=dict(period_four=orbit4(),polarization=[polarization(L,q) for L in [10,40,160] for q in [(0,0,1),(1,1,1),(2,-1,3)]],waves=waves,controls=controls,levels=levels,speeds=speeds,linearization=linearization,instability=instability())
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
