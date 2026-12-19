from decimal import Decimal as D,localcontext
from multiprocessing import Pool
from pathlib import Path
import csv,time
PI=D('3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117067982148086513282306647093844609550582231725359408128')
def sine(x):
 t=s=x;j=1
 while True:
    t=-t*x*x/((j+1)*(j+2));old=s;s+=t;j+=2
    if s==old:return s
def run(args):
 N,h,b,j,dt,prec=args
 with localcontext() as ctx:
    ctx.prec=prec
    dt=D(dt);b=D(b);K=N//2
    A=D('.009208151015845567')/2**j
    s=[sine(D(2)*PI*k/N) for k in range(K+1)]
    c=[sine(PI/2-D(2)*PI*k/N) for k in range(K+1)]
    s=s+[-v for v in s[:0:-1]];c=c+c[:0:-1]
    factor=(1-c[1])/(1-c[h])
    omega=lambda k:((1-c[(k*h)%N])*factor/4).sqrt()
    m=omega(1);n=omega(K)
    a=[1+A*(c[k]+b*c[k*K%N]) for k in range(N)]
    v=[A*(m*s[k]+b*n*s[k*K%N]) for k in range(N)]
    coeff=dt*dt*factor/16
    # Direct charge from antisymmetric cross products in real sites.
    W=[sum(k*s[k*l%N] for k in range(1,K+1)) for l in range(1,K+1)]
    def J(x,y):
        value=D(0)
        for l,w in enumerate(W,1):
            value+=w*sum(x[i]*(y[(i+l)%N]-y[i-l]) for i in range(N))
        return value/(N*N*dt)
    def energy(a,v):
        return (sum(x*x for x in v)/2+factor*sum((a[k]*a[k]-a[k-h]*a[k-h])**2 for k in range(N))/64)/N
    start=energy(a,v);J0=A*A*(m+K*n*b*b)/4
    peak=D(0);drift=D(0);imax=0
    prev=None;last=round(D(100)/dt)
    for step in range(last+1):
        g=[x*x-1 for x in a]
        F=[coeff*x*(2*g[i]-g[i-h]-g[(i+h)%N]) for i,x in enumerate(a)]
        u=[x+dt*y-f/2 for x,y,f in zip(a,v,F)] if not step else [2*x-y-f for x,y,f in zip(a,prev,F)]
        cur=J(a,u)
        if not step:
            initial=cur
            assert abs(cur/J0-1)<D('1e-46')
        if step%20==0:
            # independent direct Fourier projection
            check=0
            for k in range(1,K+1):
                X=sum(a[i]*c[k*i%N] for i in range(N));Y=sum(a[i]*s[k*i%N] for i in range(N))
                U=sum(u[i]*c[k*i%N] for i in range(N));V=sum(u[i]*s[k*i%N] for i in range(N))
                check+=k*(X*V-Y*U)
            assert abs(check/(N*N*dt)/cur-1)<D('1e-46')
            if step:
                e=energy(a,[(x-y)/(2*dt) for x,y in zip(u,prev)])
                drift=max(drift,abs(e/start-1))
        y=abs(cur/initial-1)
        if y>peak:peak=y;imax=step
        prev,a=a,u
    return dict(N=N,hop=h,b=b,j=j,dt=dt,digits=prec,A=A,m=m,n=n,J0=initial,eps=peak,tpeak=dt*imax,end=cur/initial-1,dE=drift)
def jobs():
 for N in [5,7,9]:
    for h in [1,2]:
        for b in ['0','.1']:
            for j in [0,2,4,6,8,9,10,11,12]:yield N,h,b,j,'.05',80
            for j in [11,12]:
                yield N,h,b,j,'.05',110
                yield N,h,b,j,'.025',80
if __name__=='__main__':
 with Pool(3) as p,open('sites.csv','w') as fp:
    wr=None
    for r in p.imap(run,jobs()):
        if wr is None:wr=csv.DictWriter(fp,fieldnames=r.keys());wr.writeheader()
        wr.writerow(r);fp.flush()
