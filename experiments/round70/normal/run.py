from pathlib import Path
from math import log,exp,acosh,cos,sin,pi,sqrt
import tempfile,json,subprocess
root=Path(__file__).resolve().parent
g=json.loads((root.parents[1]/'round69/extension/results.json').read_text())['g']
N=len(g)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'diag'
    subprocess.run(['c++','-std=c++17','-O3',root/'diagonal.cpp','-o',exe],check=True)
    spectrum=sorted([list(map(float,r.split())) for r in subprocess.check_output([exe],input=str(N)+' '+' '.join(map(str,g)),text=True).splitlines()])
eig=[r[0] for r in spectrum]
def A(h,i):
    return .25*(h[i-1]+h[(i+1)%N]-2*h[i])+h[i-5]+h[(i+5)%N]-2*h[i]
err=max(abs(A(v,i)+(.2*log(g[i])+lam)*v[i]) for lam,*v in spectrum for i in range(N))
print(err,eig[:10],eig[-1])
def oscillator(F):
    dt=.2/F
    def solve(a):
        x=[a,a]
        for _ in range(16*F):
            u=x[-1]
            x.append(2*u-x[-2]+dt**2*u*(.2*log(abs(u))-1))
        return x[1:]
    lo,hi=.5,3
    for _ in range(60):
        mid=(lo+hi)/2
        x=solve(mid)
        if x[8*F]+x[8*F-1]<0:lo=mid
        else:hi=mid
    x=solve(mid)
    assert abs(x[0]+x[-1])<1e-11
    return x[:-1]
def trace(l,x):
    a,b,c,d=1.,0.,0.,1.
    dt=3.2/len(x)
    for u in x:
        y=2-dt**2*(l+.8-.2*log(abs(u)))
        a,b,c,d=y*a+b,-a,y*c+d,-c
    return a+d
def growth(l,x):
    tr=trace(l,x)
    return acosh(max(1.,abs(tr)*.5))/3.2
def nonlinear(x,idx,eps,periods=1):
    v=spectrum[idx][1:]
    dt=3.2/len(x)
    def run(p,q):
        a=[x[0]*u+p*z for u,z in zip(g,v)]
        b=[x[0]*u+q*z for u,z in zip(g,v)]
        out=[]
        for it in range(len(x)*periods):
            b,a=a,[2*s-b[i]+dt*dt*(A(a,i)+s*(.1*log(max(1e-100,s*s))-1)) for i,s in enumerate(a)]
            if (it+1)%len(x)==0:
                out.append([sum(c*d for c,d in zip(y,v)) for y in (a,b)])
        return out
    result=[0.]*periods
    for j,(p,q) in enumerate(((eps,0),(0,eps))):
        plus=run(p,q);minus=run(-p,-q)
        for i in range(periods):result[i]+=(plus[i][j]-minus[i][j])/(2*eps)
    trace1=trace(eig[idx],x)
    u,w=2,trace1
    errors=[]
    for r in result:
        errors.append(abs(r-w));u,w=w,trace1*w-u
    return dict(index=idx,eps=eps,periods=periods,predicted=trace1,measured=result,max_error=max(errors))
def stats(F):
    x=oscillator(F)
    one=[(i,l,growth(l,x)) for i,l in enumerate(eig[2:],2) if growth(l,x)>1e-5]
    # Multiplying the one-dimensional propagator costs O(F). Cache background coefficients.
    y=[2-(.2/F)**2*(.8-.2*log(abs(u))) for u in x]
    def rate(l):
        a,b,c,d=1,0,0,1
        shift=(.2/F)**2*l
        for v in y:
            z=v-shift
            a,b,c,d=z*a-c,z*b-d,a,b
        return acosh(max(1,abs(a+d)/2))/3.2
    two=max((rate(a+eig[j]),i,j,a+eig[j]) for i,a in enumerate(eig) for j in range(1,i+1)) if F<=16 else None
    direct=[]
    if F in [1,4,16]:
        for i in [1,2,69,71]:
            direct.append(nonlinear(x,i,1e-7))
        if F==1:
            for e in (1e-5,1e-6,1e-7):
                direct.append(nonlinear(x,69,e,60))
    unif=[(j,growth(4*sin(5*pi*j/N)**2+sin(pi*j/N)**2,x)) for j in range(1,N//2+1)]
    out=dict(F=F,peak=x[0],min_abs=min(map(abs,x)),higher_growth=one,two=two,
             uniform_max=max(unif,key=lambda t:t[1]),direct=direct)
    print(F,one,two,out['uniform_max'],[(r['periods'],r['max_error'],r['measured'][-1]) for r in direct])
    return out
from edge import edge
def continuous(n):
    # U=A sin(theta), theta=pi s^2/2. Compose exact midpoint constant-frequency transfer matrices.
    theta=[pi/2*((j+.5)/n)**2 for j in range(n)]
    logs=[log(sin(t)) for t in theta]
    shape=[1.1+.2*y*(sin(t)/cos(t))**2 for t,y in zip(theta,logs)]
    def increments(a):
        return [pi*(j+.5)/(n*n*sqrt(b-.2*a)) for j,b in enumerate(shape)]
    lo,hi=0.,1.
    for _ in range(50):
        a=(lo+hi)/2
        if sum(increments(a))>1.6:hi=a
        else:lo=a
    dt=increments(a)
    def rate(l):
        p,q,r,s=1.,0.,0.,1.
        for h,y in zip(dt,logs):
            freq=sqrt(l+.8-.2*(a+y))
            c,t=cos(h*freq),sin(h*freq)
            p,q,r,s=c*p+t/freq*r,c*q+t/freq*s,c*r-t*freq*p,c*s-t*freq*q
        return acosh(max(1.,abs(p*s+q*r)))/3.2
    rates=[[i,rate(eig[i])] for i in (2,69,71,72,73,74)]
    print(n,exp(a),rates)
    return dict(n=n,amplitude=exp(a),rates=rates)
result=dict(continuum=[continuous(n) for n in (512,2048,8192)],residual=err,eigenvalues=eig,precision=[edge(45),edge(65)],rates=[stats(f) for f in (1,2,4,16,64,256)])
with tempfile.TemporaryDirectory() as d:
    t=Path(d)/'tangent'
    subprocess.run(['c++','-std=c++17','-O3',root/'tangent.cpp','-o',t],check=True)
    checks=[0,1,2,69,71]
    readings=subprocess.check_output([t],text=True,input=' '.join(str(eig[i]) for i in checks))
    result['tangent']={i:list(map(float,r.split())) for i,r in zip(checks,readings.splitlines())}
    print(result['tangent'])
(root/'results.json').write_text(json.dumps(result,indent=2)+'\n')
