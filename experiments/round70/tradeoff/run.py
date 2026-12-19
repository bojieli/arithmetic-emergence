"""Standard-library CPU controls for the sign and profile theorem."""
from math import sin,cos,pi,sqrt,log,exp,acos,acosh
from pathlib import Path
import json

# Same transverse profile solver as round69/extension.
def solve(n):
    m=n//2
    q=[.5-.05*(i*.2)**2/1.01 for i in range(m+1)]
    for iteration in range(40):
        rows=[]
        for i,x in enumerate(q):
            row=[0.]*(m+2)
            row[i]=.2
            f=.2*x
            for step,w in [(1,.25),(-1,.25),(5,1),(-5,1)]:
                j=(i+step)%n
                j=min(j,n-j)
                g=w*exp(q[j]-x)
                f+=g-w
                row[j]+=g
                row[i]-=g
            row[-1]=-f
            rows.append(row)
        err=max(abs(r[-1]) for r in rows)
        if err<1e-12:break
        for i in range(m+1):
            p=max(range(i,m+1),key=lambda j:abs(rows[j][i]))
            rows[p],rows[i]=rows[i],rows[p]
            rows[i]=[v/rows[i][i] for v in rows[i]]
            for j in range(m+1):
                if i!=j and rows[j][i]:
                    rows[j]=[a-rows[j][i]*b for a,b in zip(rows[j],rows[i])]
        q=[x+r[-1] for x,r in zip(q,rows)]
    assert err<1e-12 and q[0]>.4
    g=[exp(q[min(i,n-i)]) for i in range(n)]
    norm=sum(x*x for x in g)
    bal=sum(.25*(g[(i+1)%n]-x)**2+(g[(i+5)%n]-x)**2-.2*x*x*log(x) for i,x in enumerate(g))
    out=dict(n=n,iterations=iteration,err=err,peak=g[0],tail=g[m],norm2=norm,energy_residual=bal,
             fraction5=sum(x*x for i,x in enumerate(g) if min(i,n-i)<=25)/norm)
    print(out)
    return g,out

def lattice(n):
    g,d=solve(n)
    def err(i,a,cutoff,u):
        x=g[i]
        ratio=lambda y:a*log(max(y*y,cutoff))
        return sum(w*(g[(i+k)%n]/x-1) for k,w in ((1,.25),(-1,.25),(5,1),(-5,1)))+ratio(x*u)-ratio(u)
    d['residuals']=[dict(alpha=a,cutoff=cut,u=u,error=max(abs(err(i,a,cut,u)) for i in range(n)))
       for a,cut,u in ((.1,0,1),(-.1,0,1),(.1,1e-100,1),(.1,1e-100,1e-60))]
    return d

d=log(2)/3
w=2*pi/d
def ratio(z):
    return -1+2*alpha*z-eps*(sin(w*z)+.5*w*cos(w*z))
def curvature(z):
    return 1-2*alpha*(1+z)+eps*((1-w*w/2)*sin(w*z)+1.5*w*cos(w*z))
def R(A,t):
    x=sin(t)
    z=log(A)
    if x==1:return -ratio(z)
    base=1+alpha-2*alpha*z+eps*sin(w*z)
    if x==0:return base
    h=log(x)
    return base+x*x/(1-x*x)*(2*alpha*h-2*eps*cos(w*(z+h/2))*sin(w*h/2))
def period(A,N=1024):
    h=pi/(2*N)
    return 4*h/3*sum((1 if i in (0,N) else 4 if i%2 else 2)/sqrt(R(A,h*i)) for i in range(N+1))
def quarter(A,l,N):
    def deriv(s,y):
        if not s:return (0,)*4
        t=pi/2*s**4
        h=2*pi*s**3/sqrt(R(A,t))
        f=-h*(l+curvature(log(A*sin(t))))
        a,b,c,d=y
        return h*c,h*d,f*a,f*b
    h=1/N
    y=(1.,0.,0.,1.)
    for i in range(N):
        def stage(k,frac):
            return deriv((i+frac)*h,tuple(z+h*frac*v for z,v in zip(y,k)))
        u=deriv(i*h,y)
        v=stage(u,.5)
        w=stage(v,.5)
        x=stage(w,1.)
        y=tuple(z+h*(a+2*b+2*c+d)/6 for z,a,b,c,d in zip(y,u,v,w,x))
    a,b,c,d=y
    return 2*(a*d+b*c),a*d-b*c


def check(A,N):
    h=1e-5
    p=period(A,N)
    dp=(period(A*exp(h),N)-period(A*exp(-h),N))/(2*h)
    q,det=quarter(A,0,N)
    l=.001
    a,_=quarter(A,l,N)
    b,_=quarter(A,-l,N)
    return dict(alpha=alpha,eps=eps,A=A,N=N,T=p,dTdlogA=dp,det_error=det-1,
        phase_error=q+2,halftrace=a,trace_slope=(a*a-b*b)/(2*l),edge_error=quarter(A,2*alpha,N)[0]+2 if not eps else None)

def finite():
    weight=4*alpha*d
    err=[]
    for j in range(-300,301):
        z=j/17
        for x,y in ((d,-2*d),(-2*d,d)):
            err.append(abs(weight*(exp(y-x)-1)+ratio(z+x)-ratio(z)))
    return dict(weight=weight,log_profile=[d,-2*d],max_error=max(err))

if __name__=='__main__':
    out=dict(lattice=[lattice(n) for n in (100,200,300)],signed=[])
    eps=0
    for alpha in (-.1,.1):
        for A in (.1,1,10):
            r=check(A,1024)
            assert abs(r['edge_error'])<1e-8 and alpha*r['trace_slope']>0
            out['signed'].append(r)
    alpha=.1
    eps=.01
    out['finite']=finite()
    scan=[dict(A=exp(i*d/32),dTdlogA=(period(exp(i*d/32+.00001))-period(exp(i*d/32-.00001)))/.00002) for i in range(32)]
    out['scan']=scan
    best=min(scan,key=lambda x:x['dTdlogA'])['A']
    out['example']=[check(best,N) for N in (512,1024,2048,4096)]
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out['finite'],out['example'][-1])
