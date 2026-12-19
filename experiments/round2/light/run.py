"""Cubic plane-wave launches with an independent scalar control. Python 3.9+."""
import cmath, math, json
from pathlib import Path
if not __debug__: raise RuntimeError("enable assertions")
H,V=.5,.5
D=(1,2,-1)
STEPS=160

def cross(a,b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))

def dot(a,b):
    return sum(x.conjugate()*y for x,y in zip(a,b))

def norm(a):
    return math.sqrt(dot(a,a).real)

def unit(a):
    r=norm(a)
    return tuple(x/r for x in a)

def measure(n):
    k=math.tau/n
    z=[cmath.exp(1j*k*j) for j in range(n)]
    diff=tuple(cmath.exp(1j*k*d)-1 for d in D)
    p=norm(diff)
    e1=unit((-diff[1].conjugate(),diff[0].conjugate(),0j))
    e2=unit(tuple(a.conjugate() for a in cross(diff,e1)))
    basis=(e1,e2)
    assert abs(dot(e1,e2))<1e-12 and max(abs(dot(diff,v)) for v in basis)<1e-12
    theta=2*math.asin(H*V*p/2)
    def real(a):return [[(w*u).real for u in z] for w in a]
    def demod(a):return [2*dot(z,f)/n for f in a]
    def proj(a):return [dot(v,a) for v in basis]
    def delta(i,f,s):
        offset=s*D[i]
        return [f[(j+offset)%n]-x for j,x in enumerate(f)]
    def curl(F,s):
        return [[x-y for x,y in zip(delta(i-2,F[i-1],s),delta(i-1,F[i-2],s))] for i in range(3)]
    def div(F,s):
        return max(abs(sum(row)) for row in zip(*(delta(i,f,s) for i,f in enumerate(F))))
    def axpy(A,B):
        return [[x-H*V*y for x,y in zip(a,b)] for a,b in zip(A,B)]
    def err(A,B):return max(abs(x-y) for a,b in zip(A,B) for x,y in zip(a,b))
    def launch(e):
        E=real(e)
        b=tuple(-1j*cmath.exp(.5j*theta)*a/p for a in cross(diff,e))
        B=real(b)
        ge=gb=field_error=0.
        amplitudes=[]
        for t in range(STEPS+1):
            phase=cmath.exp(-1j*theta*t)
            ge=max(ge,div(E,-1))
            gb=max(gb,div(B,1))
            field_error=max(field_error,err(E,real([w*phase for w in e])),err(B,real([w*phase for w in b])))
            amplitudes.append(proj(demod(E)))
            if t==STEPS:break
            B=axpy(B,curl(E,1))
            E=axpy(E,curl(B,-1)) # C* = -curl with adjoint differences
        return amplitudes,ge,gb,field_error

    def scalar(a):
        # Independent scalar solutions using the same dt and nearest-neighbor Laplacian.
        old=[(u*a*cmath.exp(1j*theta)).real for u in z]
        now=[(u*a).real for u in z]
        out=[]
        for _ in range(STEPS+1):
            amp=2*dot(z,now)/n
            out.append(proj([amp*w for w in e1]))
            nxt=[2*x-y+(H*V)**2*sum(now[(j+d)%n]+now[(j-d)%n]-2*x for d in D)
                 for j,(x,y) in enumerate(zip(now,old))]
            old,now=now,nxt
        return out
    def area(u,v):return abs(u[0]*v[1]-u[1]*v[0])/(norm(u)*norm(v))
    a,b=map(launch,basis)
    s1,s2=scalar(1),scalar(1j)
    gauss=max(a[1],b[1])
    bianchi=max(a[2],b[2])
    residual=max(a[3],b[3])
    min_volume=min(area(u,v) for u,v in zip(a[0],b[0]))
    max_scalar=max(area(u,v) for u,v in zip(s1,s2))
    scalar_error=max(abs(x[0]-alpha*cmath.exp(-1j*theta*t)) for alpha,seq in ((1,s1),(1j,s2)) for t,x in enumerate(seq))
    invalid=real(unit(diff))
    longitudinal=div(invalid,-1)
    assert max(gauss,bianchi,residual,abs(min_volume-1),max_scalar,scalar_error)<1e-10
    assert longitudinal>.9*p
    # Unwrap by taking the complex argument of one-step correlations.
    omega=-cmath.phase(sum(dot(u,v) for u,v in zip(a[0],a[0][1:])))/H
    return dict(N=n,theta=theta,omega_observed=omega,omega_predicted=theta/H,
                phase_speed=omega/(norm(D)*k),max_gauss=gauss,max_magnetic_divergence=bianchi,
                max_field_error=residual,min_normalized_abs_det_EM=min_volume,
                max_normalized_abs_det_scalar=max_scalar,max_scalar_error=scalar_error,
                invalid_longitudinal_gauss=longitudinal)
if __name__=='__main__':
    data=dict(direction=D,dt=H,speed=V,steps=STEPS,runs=[measure(n) for n in (16,32,64,128)])
    print(json.dumps(data,indent=2))
    Path(__file__).with_name("results.json").write_text(json.dumps(data,indent=2)+"\n")
