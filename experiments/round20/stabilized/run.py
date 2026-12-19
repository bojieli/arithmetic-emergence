"""Finite-size weak static exchange with an effective radion mass. Standard library."""
import math as m,json
from pathlib import Path
a=.1
def clock(r):
    k=2*m.pi*r/12
    w=m.sqrt(1+3*a+k*k)
    e=w*w+a/2
    return ((1+2.5*a+3*k*k)/e,w*k/e,.25/e)
dust=(1.,0.,0.)
def screen(x):return (1+x)*m.exp(-x)
def enclosed(R,t):
    u=R*m.sqrt(t)
    return m.erf(u)-2*u*m.exp(-u*u)/m.sqrt(m.pi)
def drho(R,t):
    y=8*m.pi*t*R**3*(t/m.pi)**1.5*m.exp(-t*R*R)
    return y,y*(10*t-4*t*t*R*R)
def exterior(R,t,mu):
    # Force of a normalized Gaussian, in units of inverse squared separation
    if mu==0:return enclosed(R,t)
    u=R*m.sqrt(t);v=mu/(2*m.sqrt(t))
    assert v<15
    return .5*m.exp(v*v)*((1+mu*R)*m.exp(-mu*R)*m.erfc(v-u)-
                                  (1-mu*R)*m.exp(mu*R)*m.erfc(v+u))-2*u*m.exp(-u*u)/m.sqrt(m.pi)
def forces(R,mu,A,B,t):
    sa,ja,ka=A;sb,jb,kb=B
    y=exterior(R,t,mu)
    f=enclosed(R,t);d1,d2=drho(R,t)
    tensor=f+(ka+kb)*d1-3*ka*kb*d2
    scalar=(sa*sb*y-(ka*sb+kb*sa)*(d1-mu**2*y)+ka*kb*(d2-mu**2*d1+mu**4*y))/3
    vector=-4*ja*jb*f
    return tensor,scalar,vector
def direct(R,mu,A,B,t,n):
    sa,ja,ka=A;sb,jb,kb=B
    # Composite Simpson applied to radial Fourier inversion
    h=16*m.sqrt(t)/n
    def term(i):
        q=h*i;z=q*q
        factor=(4 if i%2 else 2 if i<n else 1)*m.exp(-z/(4*t))*(m.sin(q*R)/q-R*m.cos(q*R))
        return (factor*(1+(ka+kb)*z-3*ka*kb*z*z),
                factor*z/(z+mu**2)*(sa-ka*z)*(sb-kb*z)/3,
                -4*ja*jb*factor)
    return [2*h/(3*m.pi)*m.fsum(seq) for seq in zip(*(term(i) for i in range(1,n+1)))]
def eta(x,y):
    return 2*abs(x-y)/(abs(x)+abs(y))
def compare(A,B,C,R,mu,t,vector):
    f,g=[forces(R,mu,A,b,t) for b in [B,C]]
    u=f[0]+f[1]+vector*f[2];v=g[0]+g[1]+vector*g[2]
    du=m.fsum([f[0]-g[0],f[1]-g[1],vector*(f[2]-g[2])])
    return dict(first=u,second=v,eta=2*abs(du)/(abs(u)+abs(v)))
def point(r,s,x,H=1):
    a,b,_=r;c,d,_=s
    return 1+a*c*screen(x)/3-4*H*b*d
def threshold(fun,target):
    lo,hi=0.,80.
    assert fun(lo)>target and fun(hi)<target
    for _ in range(65):
        mid=(lo+hi)/2
        if fun(mid)>target:lo=mid
        else:hi=mid
    return hi
def pointeta(a,b,c,x):
    u,v,w=a[0],b[0],c[0]
    return abs(u*(v-w))*screen(x)/(3+.5*u*(v+w)*screen(x))
z,p,n,t=map(clock,[0,1,-1,3])
thresholds=dict(gamma_proxy=threshold(lambda x:2*screen(x)/(3+screen(x)),2e-5),
                differential=threshold(lambda x:pointeta(dust,z,p,x),1e-13))
print(thresholds)
# Calibrate the exterior dust orbit and compare deflection at fixed source.
sweep=[]
for R in [4,8,12,24,48]:
 for x in [0,1,3,6,10,13,16,24,32,40]:
    mu=x/R
    if mu>3:continue
    for i,cl in [(0,z),(1,p),(3,t)]:
        T,S,V=forces(R,mu,cl,dust,a)
        sweep.append(dict(source=i,R=R,x=x,mu=mu,T=T,S=S,point_S=cl[0]*screen(x)/3,
                          bending_same_impact_ratio=-m.expm1(-a*R*R)/(T+S),
                          lens_vs_GR_same_tensor_source=T/(T+S)))
# Verify both independent representations over the full range.
errs=[];qerrs=[]
for R in [1,4,8,16,32,48]:
    for mu in (0,.01,.2,.5,1.,2.,3.):
        for A,B,T in [(z,dust,a),(p,z,a/2),(p,p,a/2),(t,n,a/2)]:
            exact=forces(R,mu,A,B,T)
            coarse=direct(R,mu,A,B,T,1024)
            fine=direct(R,mu,A,B,T,4096)
            errs.append(max(abs(b-c) for b,c in zip(exact,fine)))
            qerrs.append(max(abs(b-c) for b,c in zip(coarse,fine)))
print(len(errs),max(errs),max(qerrs))
assert max(errs)<1e-11
for A in [dust,z,p,t,n]:
    for B in [dust,z,p,t,n]:
        assert abs(sum(forces(48,0,A,B,a/2))-point(A,B,0))<1e-12
finite=[]
for R in [8,16,24,32,48]:
    for x in [0,3,6,10,13,16,24,32,36,40]:
        if x/R>3:continue
        mu=x/R
        u=compare(dust,z,p,R,mu,a,True)
        v=compare(p,p,n,R,mu,a/2,True)
        ctrl=compare(p,p,n,R,mu,a/2,False)
        assert ctrl["eta"]==0
        # average opposite distributions independently, as separate conserved species
        m1=compare((p[0],0,p[2]),p,n,R,mu,a/2,True)
        assert m1==ctrl
        finite.append(dict(R=R,x=x,mu=mu,neutral_source=u,current_source=v,neutralized=m1,
                           point_eta=pointeta(dust,z,p,x)))
        if R==48 and x in (0,13,40):print(finite[-1])
# Thresholds with finite-size orbital correction vs same Einstein matter model.
fix=[]
for R in (24,32,48):
    def light(mu):
        T,S,_=forces(R,mu,p,dust,a)
        return 2*S/(T+S)
    def diff(mu):
        U,V=[forces(R,mu,dust,cl,a) for cl in (z,p)]
        return abs((U[0]-V[0])+(U[1]-V[1]))/(.5*sum(U+V))
    if R==24:continue # unequal tensor tails already visible
    def bisect(fun,tol):
        lo=0.;hi=2.
        assert fun(hi)<tol
        for _ in range(60):
            m0=(lo+hi)/2
            if fun(m0)<tol:hi=m0
            else:lo=m0
        return hi*R
    fix.append(dict(R=R,x_lens=bisect(light,2e-5),x_fall=bisect(diff,1e-13)))
print(fix)
# Toy solar geometry, no measured distances. Exterior ray passes at b=1,
# the source is a sphere of radius .5 and orbital calibration is at D=100.
def uniform(z):
    if abs(z)<.01:return 1+z*z/10+z**4/280
    return 3*(z*m.cosh(z)-m.sinh(z))/z**3
def sphere(x):
    # Spherical shell theorem for a Yukawa potential applies with the uniform form factor
    W=uniform(x/200)*screen(x)
    lens=(1+W/3)**-1
    y=x/100
    return dict(x=x,ratio=lens,gamma_mismatch=2*W/(3+W),
                clock_excess_at_b=uniform(x/200)*m.exp(-y)/3,
                orbit_force_excess=W/3,fall_zero_vs_one=abs(z[0]-p[0])*W/(3+.5*(z[0]+p[0])*W))
proxy=[sphere(x) for x in (0,1,10,14,32,40,100)]
print(proxy[3])
thresholds['uniform_light']=threshold(lambda x:sphere(x)['gamma_mismatch'],2e-5)
thresholds['uniform_fall']=threshold(lambda x:sphere(x)['fall_zero_vs_one'],1e-13)
thresholds['vector_differential']=threshold(lambda x:8*p[1]**2*screen(x),1e-13)
print(thresholds)
# Refine independent quadrature near narrow Fourier scale
few=[]
for N in (1024,2048,4096,8192):
    exact=forces(48,.01,z,dust,a)
    est=direct(48,.01,z,dust,a,N)
    few.append(dict(n=N,error=max(abs(b-c) for b,c in zip(exact,est))))
print(few)

Path(__file__).with_name('results.json').write_text(json.dumps(dict(alpha=a,sphere=proxy,stress_check=few,point_tolerances=thresholds,finite_tolerances=fix,
    comparison_count=len(errs),max_absolute_error=max(errs),max_refinement_change=max(qerrs),sweep=sweep,differential=finite),indent=2)+'\n')
