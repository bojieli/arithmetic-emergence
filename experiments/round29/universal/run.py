"""Static log-clock responses. Python 3 standard library."""
from pathlib import Path
from math import exp,sqrt,pi,sin,cos,erf,fsum
import json
a=.1

def tridiagonal(diag,b,rhs):
    # matrix with constant upper and lower diagonals b
    diag=diag[:]
    u=rhs[:]
    for i in range(1,len(diag)):
        w=b/diag[i-1]
        u[i]-=w*u[i-1]
        diag[i]-=w*b
    u[-1]/=diag[-1]
    for i in reversed(range(len(u)-1)):
        u[i]=(u[i]-b*u[i+1])/diag[i]
    return u

def local(h,L,d,tag=0):
    z=[j*h for j in range(-round(L/h)+1,round(L/h))]
    g=[(a/pi)**.25*exp(-a*x*x/2) for x in z]
    def inner(p,q):return h*fsum(x*y for x,y in zip(p,q))
    diag=[2/h**2+a*a*x*x-a+(pi*tag/6)**2 for x in z]
    def solve(u):return tridiagonal(diag,-1/h**2,u)
    def source(d):
        return [(a/pi)**.25*sqrt(a/2)*(2*x-d)*exp(-a*(x-d)**2/2)/sqrt(1+a*d*d/2) for x in z]
    S,T=source(d),source(-d)
    B=solve(T)
    if not tag:
        Z=solve(g)
        mu=inner(B,g)/inner(Z,g)
        B=[x-mu*y for x,y in zip(B,Z)]
    x=a*d*d/2
    def terms():
        c=exp(-x)
        for n in range(100):
            yield c*(n+1)/((1+x)*(2*a*(n+1)+(pi*tag/6)**2))
            c*=-x/(n+1)
    expected=fsum(terms())
    if not tag:assert abs(expected-exp(-2*x)/(2*a*(1+x)))<2e-15
    return dict(h=h,L=L,offset=d,tag=tag,source_norm=inner(S,S),phase_overlap=inner(g,S),
            fd=inner(S,B),oscillator=expected,error=abs(inner(S,B)-expected))

def homogeneous():
    # Direct Fourier response, residues for unit amplitude, phase,
    # charge density and longitudinal gradient vertices on j=0.
    rows=[]
    for q in [1.,.1,.01,.001,.0001]:
        q2=q*q
        C=2-a
        low=q2*(q2-2*a)/(q2+C+sqrt(C*C+4*q2))
        rows.append(dict(q=q,lower_frequency_squared=low,phase=1/q2,density=1/(q2-2*a),
            q2_phase=1.,q2_density=q2/(q2-2*a),q2_charge=4*q2/(q2-2*a),
            q2_longitudinal_current=q2,q2_transverse_current=0.,
            q2_density_tag1=q2/(q2+(pi/6)**2-2*a)))
    return rows

def radial():
    # Solve y'' + 2 alpha y = 0 for y=4 pi r G, y(0)=1, y'(0)=0.
    rows=[]
    for h in (.02,.01,.005):
        y,z=1.,1.-a*h*h
        err=0.
        for i in range(1,round(30/h)+1):
            r=i*h
            exact=cos(sqrt(2*a)*r)
            err=max(err,abs(z-exact))
            if i in [round(x/h) for x in (1,5,10,15,20,25,30)]:
                rows.append(dict(h=h,r=r,ratio=z,exact=exact,stable_control=exp(-sqrt(2*a)*r)))
            y,z=z,2*(1-a*h*h)*z-y
        assert err<.3*h*h
    return rows

def gradient_pair(r,width=1.):
    # G=erf(r/(2 width))/(4 pi r) for two Gaussian monopoles.
    # Cross gradients have kernel -Hessian(G), computed by differencing G.
    def G(x,y):
        s=sqrt(x*x+y*y)
        return erf(s/(2*width))/(4*pi*s)
    h=.0001*r
    monopole=G(r,0)
    axial=(2*monopole-G(r-h,0)-G(r+h,0))/h**2
    lateral=(2*monopole-2*G(r,h))/h**2
    return dict(r=r,monopole_times_4pir=4*pi*r*monopole,axial_times_4pir3=4*pi*r**3*axial,
                transverse_times_4pir3=4*pi*r**3*lateral)

def tagged(j,s):
    # Integrate flat Gaussian charge, scalar intensity, energy, internal current.
    h=.02
    k=pi*j/6
    omega=s*sqrt(1+k*k+3*a)
    w=[4*pi*h*(h*i)**2*exp(-a*(h*i)**2) for i in range(1600)]
    I=fsum(w)
    Q=omega*I
    M=.5*fsum(v*(omega**2+1+k*k+a+2*a*a*(h*i)**2) for i,v in enumerate(w))
    assert abs(M/((pi/a)**1.5*(omega**2+.5*a))-1)<1e-13
    return dict(j=j,s=s,intensity=I,Q=Q,M=M,I_per_M=I/M,Q_per_M=Q/M,internal_per_M=k*I/M)

def mixed(j,limit):
    # For each nonzero internal sideband, find the closest oscillator level.
    rows=[]
    for t in range(1,limit+1):
        K,k=pi*j/6,pi*t/6
        offset=k*k-a-sqrt(a*a+4*K*K*k*k)
        n=max(0,round(-offset/(2*a)))
        rows.append(dict(relative_tag=t,oscillator_n=n,lambda_min_branch=offset+2*a*n))
    return dict(j=j,closest=min(rows,key=lambda x:abs(x['lambda_min_branch'])),limit=limit)

res=dict(mixed_tags=[mixed(j,48) for j in range(4)],localized=[local(h,32,d) for h in (.2,.1,.05,.025) for d in (0.,2.,4.,6.,8.)],
    box_check=local(.025,40,8.),local_tags=[local(.025,32,2.,t) for t in (0,1,2,3)],
    homogeneous=homogeneous(),radial=radial(),gradient_pair=[gradient_pair(r) for r in (3,6,12,24,48)],
    tags=[tagged(j,s) for j in (0,1,3,-3) for s in (1,-1)])
assert max(u['error'] for u in res['localized'] if u['h']==.025)<.0001
assert abs(res['gradient_pair'][-1]['axial_times_4pir3']+2)<1e-6
assert abs(res['gradient_pair'][-1]['transverse_times_4pir3']-1)<1e-6
Path(__file__).with_name('results.json').write_text(json.dumps(res,indent=2)+'\n')
for key in res:
    if key=='localized':print(key,[(u['h'],u['offset'],u['fd'],u['oscillator'],u['error']) for u in res[key]])
    elif key=='radial':print(key,[x for x in res[key] if x['h']==.005])
    elif key=='tags':print(key,res[key][::2])
    else:print(key,res[key])
