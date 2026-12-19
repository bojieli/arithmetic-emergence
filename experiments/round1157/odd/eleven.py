from sites import D,localcontext,csv,Pool,PI,sine

def run(args):
 N=11
 alpha,L,b,j,dt,prec=args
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
def jobs():
 for alpha in ('0','.35'):
    for label,b in [(5,'0'),(5,'1'),(2,'.1')]:
        for j in [4,5,10,11,12]:
            yield alpha,label,b,j,'.05',80
            if j>=11:
                yield alpha,label,b,j,'.025',80
                yield alpha,label,b,j,'.05',110

if __name__=='__main__':
 from decimal import getcontext
 getcontext().prec=100
 results={}
 with Pool(3) as p,open('eleven.csv','w') as fp:
    wr=None
    for job,r in zip(jobs(),p.imap(run,jobs())):
        if wr is None:wr=csv.DictWriter(fp,fieldnames=r.keys());wr.writeheader()
        wr.writerow(r)
        results[job]=r['eps']
        assert r['dE']<D('.001')
 print('alpha added_label b peak12 ratio4 ratio10 ratio11 ratio11_halfdt precision_err dt_err')
 for a in ('0','.35'):
    for L,b,target in [(5,'0',512),(5,'1',2),(2,'.1',16)]:
        e=lambda j,dt='.05',prec=80:results[a,L,b,j,dt,prec]
        ratios=[e(j)/e(j+1) for j in [4,10,11]]+[e(11,'.025')/e(12,'.025')]
        dp=max(abs(e(j)/e(j,prec=110)-1) for j in [11,12])
        dh=max(abs(e(j)/e(j,'.025')-1) for j in [11,12])
        print(a,L,b,f'{e(12):.9g}',*[f'{v:.9f}' for v in ratios],f'{dp:.4g}',f'{dh:.4g}')
        assert dp<D('1e-15')
        assert max(abs(y/target-1) for y in ratios[1:])<D('.02')
