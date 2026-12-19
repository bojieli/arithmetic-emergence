"""Periodic surrogate, independent from evolving GPU trajectories."""
import math as m,cmath,ctypes as ct,ctypes.util,json
from pathlib import Path
root=Path(__file__).resolve().parent
a=.1
B=m.tau/5
def tridiagonal(lower,diag,upper,rhs):
    r=rhs.copy();d=diag.copy()
    for i in range(1,len(r)):
        w=lower[i]/d[i-1]
        d[i]-=w*upper[i-1];r[i]-=w*r[i-1]
    r[-1]/=d[-1]
    for i in range(len(r)-2,-1,-1):
        r[i]=(r[i]-upper[i]*r[i+1])/d[i]
    return r
def profile(N,s=1):
    """Solve -D2 S - a S log S^2=lambda S, S(0)=1, S>0, on a cycle."""
    n=N//2
    u=[-.5*a*(j/s)**2 for j in range(n+1)]
    lam=a
    for step in range(80):
        lo=[];hi=[];diag=[];rhs=[]
        f0=2*s*s*(1-m.exp(u[1]))-lam
        for j in range(1,n+1):
            lf=s*s*m.exp(u[j-1]-u[j])
            rt=s*s*m.exp(u[j+1]-u[j]) if j<n else (s*s if N%2 else lf)
            rhs.append(lam+2*a*u[j]-2*s*s+lf+rt)
            lo.append(-lf if j<n or N%2 else -2*lf)
            hi.append(-rt if j<n else 0.)
            diag.append(-lo[-1]-hi[-1]-2*a)
        err=max(abs(f0),max(map(abs,rhs)))
        if err<1e-11:break
        y=tridiagonal(lo,diag,hi,rhs)
        z=tridiagonal(lo,diag,hi,[1.]*n)
        q=2*s*s*m.exp(u[1])
        dl=(f0-q*y[0])/(1+q*z[0])
        lam+=dl
        for j in range(n):u[j+1]+=y[j]+dl*z[j]
    assert err<1e-10 and max(u)==0
    return dict(N=N,s=s,lam=lam,err=err,steps=step,logprofile=[u[min(j,N-j)] for j in range(N)])
def spectral(N,matrix=None):
    """Eigenvalues and overlaps for carrier-transverse modes in residue 1."""
    lib=ct.CDLL(ct.util.find_library('lapack') or '/System/Library/Frameworks/Accelerate.framework/Accelerate')
    eig=lib.zheev_
    p=profile(N)
    u=p['logprofile']
    n=N*N
    def I(i):return ct.byref(ct.c_int(i))
    A=(ct.c_double*(2*n*n))()
    W=(ct.c_double*n)()
    work=(ct.c_double*(128*n))()
    RW=(ct.c_double*(4*n))()
    seed=[]
    def put(i,j,z):
        A[2*(i+n*j)]=z.real;A[2*(i+n*j)+1]=z.imag
    for i in range(n):
        x=i%N;y=i//N
        put(i,i,4-2*a*(u[x]+u[y]))
        for sign in (1,-1):
            put(i,(x+sign)%N+N*y,-1.)
            put(i,x+N*((y+sign)%N),-cmath.exp(1j*B*sign*x))
        x=m.remainder(x,N);y=m.remainder(y,N)
        seed.append(cmath.exp(-.5*m.hypot(a,B/2)*(x*x+y*y)-.5j*B*x*y))
    info=ct.c_int()
    eig(b'V',b'U',I(n),A,I(n),W,work,I(64*n),RW,ct.byref(info))
    assert info.value==0
    if matrix:matrix.write_bytes(bytes(A))
    norm=sum(abs(v)**2 for v in seed)
    weights=[]
    for j in range(n):
        q=sum(complex(A[2*(i+n*j)],-A[2*(i+n*j)+1])*z for i,z in enumerate(seed))
        weights.append(abs(q)**2/norm)
    assert abs(sum(weights)-1)<1e-10
    return dict(N=N,profile=p,values=W[:],weight=weights)
def trajectory(A,d,K,steps):
    f=lambda u:u*(a*m.log(u*u)-K) if u else 0.
    x=A
    prev=A+f(A)/(2*d*d)
    u=[x]
    for _ in range(steps):
        prev,x=x,2*x-prev+f(x)/(d*d)
        u.append(x)
    return u
def turning(d,K,P):
    n=P//2
    def f(A):
        u=trajectory(A,d,K,n+1)
        return u[n+1]-u[n-1]
    lo=.15;hi=3.
    assert f(lo)*f(hi)<0
    for _ in range(56):
        x=(lo+hi)/2
        if f(lo)*f(x)<=0:hi=x
        else:lo=x
    A=(lo+hi)/2
    u=trajectory(A,d,K,2*P)
    err=max(abs(u[n+i]+u[i]) for i in range(P))
    assert err<1e-10 and min(map(abs,u))>1e-5
    return A,u[:n],err
def transfer(values,d,K):
    x,y,z,w=1.,0.,0.,1.
    for a0 in values:
        b=2-(K-a*(2+m.log(a0*a0)))/(d*d)
        x,y,z,w=b*x-z,b*y-w,x,y
    return x,y,z,w
def rate(D,values,d):
    x,y,z,w=transfer(values,d,D)
    tr=x+w
    assert abs(x*w-y*z-1)<1e-8
    return m.acosh(max(1.,abs(tr)/2))*d/len(values)
def direct(D,values,d,F):
    # Two real initial conditions combined into a complex amplitude.
    x=1.;old=cmath.exp(-1j*F/d)
    count=600
    for j in range(count):
        for q in values:
            old,x=x,(2-(D-a*(2+m.log(q*q)))/(d*d))*x-old
        if j==count//2-1:mid=m.hypot(abs(old),abs(x))
    return m.log(m.hypot(abs(old),abs(x))/mid)*d/((count//2)*len(values))
def analyze(spec,s,d,P):
    prof=spec['profile']
    x=prof['lam']
    axial=profile(32*s,s)
    w=axial['lam']
    K=1+2*x+w
    F=m.sqrt(1+2*m.hypot(a,B/2)+a)
    A,u,err=turning(d,K,P)
    unstable=[]
    for j,(D,wt) in enumerate(zip(spec['values'],spec['weight'])):
        val=1+D+w
        r=rate(val,u,d)
        if r>1e-6:
            unstable.append(dict(index=j,D=D,rate=r,weight=wt,direct=direct(val,u,d,F)))
    return dict(N=spec['N'],s=s,d=d,period=P,axial_eigenvalue=w,A=A,period_defect=err,minimum=min(map(abs,u)),
                count=len(unstable),unstable=unstable,accessible=[q for q in unstable if q['weight']>1e-14])
if __name__=='__main__':
    out=[]
    for m0 in (20,30,40):
        e=spectral(m0)
        print(m0,e['profile']['lam'],e['values'][:6],e['weight'][:6],flush=True)
        for s,d,p in [(2,10,54),(4,20,110),(4,40,218),(6,30,162)]:
            y=analyze(e,s,d,p);out.append(y)
            print(s,d,y['A'],y['count'],sorted(y['accessible'],key=lambda q:-q['rate'])[:3],flush=True)
        (root/f'spectrum{m0}.json').write_text(json.dumps(e,indent=2,allow_nan=False)+'\n')
    (root/'periodic.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
