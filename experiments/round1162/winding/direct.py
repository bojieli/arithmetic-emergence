import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round1157/odd'))
from sites import D,localcontext,csv,Pool,PI,sine
PI=D('3.14159265358979323846264338327950288419716939937510582097494459230781640628620899862803482534211706798214808651328230664709384460955058223172535940812848111745028410270193852110555964462294895493038196')

def run(args):
 N,L,j,dt,prec=args
 b=int(L>1);alpha=0
 with localcontext() as ctx:
    ctx.prec=prec
    dt=D(dt);b=D(b);K=N//2
    A=D('.009208151015845567')/2**j
    s=[sine(D(2)*PI*k/N) for k in range(K+1)]
    c=[sine(PI/2-D(2)*PI*k/N) for k in range(K+1)]
    s=s+[-v for v in s[:0:-1]];c=c+c[:0:-1]
    m2=(5-D(5).sqrt())/16
    f1=4*m2*(1-D(alpha))/(1-c[1])
    f2=4*m2*D(alpha)/(1-c[2])
    omega=lambda k:((f1*(1-c[k])+f2*(1-c[2*k%N]))/4).sqrt()
    m=omega(1);n=omega(L)
    a=[1+A*(c[k]+b*c[k*L%N]) for k in range(N)]
    v=[A*(m*s[k]+b*n*s[k*L%N]) for k in range(N)]
    coeff=dt*dt/16
    # Direct charge from antisymmetric cross products in real sites.
    W=[sum(k*s[k*l%N] for k in range(1,K+1)) for l in range(1,K+1)]
    def J(x,y):
        value=D(0)
        for l,w in enumerate(W,1):
            value+=w*sum(x[i]*(y[(i+l)%N]-y[i-l]) for i in range(N))
        return value/(N*N*dt)
    def energy(a,v):
        return (sum(x*x for x in v)/2+sum(f*sum((a[k]*a[k]-a[k-h]*a[k-h])**2 for k in range(N)) for h,f in [(1,f1),(2,f2)])/64)/N
    start=energy(a,v);J0=A*A*(m+L*n*b*b)/4
    peak=D(0);drift=D(0);imax=0
    prev=None;last=round(D(100)/dt)
    for step in range(last+1):
        g=[x*x-1 for x in a]
        F=[coeff*x*(f1*(2*g[i]-g[i-1]-g[(i+1)%N])+f2*(2*g[i]-g[i-2]-g[(i+2)%N])) for i,x in enumerate(a)]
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
    return dict(N=N,alpha=alpha,label=L,b=b,j=j,dt=dt,digits=prec,A=A,m=m,n=n,J0=initial,eps=peak,tpeak=dt*imax,end=cur/initial-1,dE=drift)
refine=[(11,3),(13,3),(15,5),(17,3),(19,1),(19,2),(19,4),(19,7)]
def jobs():
 for N in [11,13,15,17,19]:
    for k in range(1,N//2+1):
        for j in (9,10):yield N,k,j,'.05',140
 for N,k in refine:
    for j in (13,14):
        for dt in ('.05','.025'):yield N,k,j,dt,140
    if (N,k) in [(19,1),(19,7)]:yield N,k,14,'.05',170

if __name__=='__main__':
 with Pool(3) as p,open('direct.csv','w') as fp:
    wr=None
    for job,r in zip(jobs(),p.imap(run,jobs())):
        if wr is None:wr=csv.DictWriter(fp,fieldnames=r.keys());wr.writeheader()
        wr.writerow(r);fp.flush()
