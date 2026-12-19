"""Rigorous barrier formula and representative log-current estimates, no gap subtraction."""
import json,math
from pathlib import Path
from math import pi,tau,cos,sin,log,log10,sqrt,gcd,acosh
def ls(x):
    return x-log(2)+math.log(-math.expm1(-2*x))
def bound(p,r):
    n=p//gcd(p,r)
    B=tau*r/p
    b=2*sin(B/2)
    L=b/(1+b)
    # Product of energy and local width for trial probes.
    u=None
    for radius in range(0,min((n-2)//2,math.ceil(3/sqrt(B)))+1):
        a=pi/(2*radius+2)
        variance=math.fsum(j*j*cos(a*j)**2 for j in range(-radius,radius+1))/(radius+1)
        z=4*sin(a/2)**2+B*B*(variance+.25)
        if u is None or z<u:u=z
    m=p//(2*r)
    threshold=2-u
    logcap=0.
    if threshold>0 and m+2<=n:
        kappa=acosh(1+threshold/2)
        logD=ls((m+1)*kappa)-ls(kappa)
        logcap=min(logcap,(log(n)-log(2)-.5*log(L)-logD)/log(10))
    return dict(p=p,r=r,n=n,U=u,L=L,m=m,log10_component_upper=logcap)

def sample(n):
    # Unit flux numerator. Twist pi/2 across n sites and k_y=0.
    D=[2+4*sin(pi*j/n)**2 for j in range(1,n)]
    def ev(x,full=False):
        a=0;der=0;logdet=0
        for d in D:
            y=d-x-a
            if y<=0:return -1
            a=1/y
            if full:
                der=(1+der)*a*a
                logdet+=log(y)
        if full:return logdet,1+2*der
        return 2-x-2*a
    lo,hi=0.,8.
    for _ in range(70):
        x=(lo+hi)/2
        if ev(x)>0:lo=x
        else:hi=x
    x=(lo+hi)/2
    det,der=ev(x,True)
    lv=(log(n)-det-log(der)-log(x)/2)/log(10)
    return dict(lambda_sample=x,log10_sample_vx=lv,schur_residual=ev(x),
                sample_W_max=2/(sqrt(x+4)+sqrt(x)))
def transfer_check(n,lam):
    # Independent transfer discriminant, used only for small n.
    A,B,C,D=1.,0.,0.,1.
    a,b,c,d=0.,0.,0.,0.
    for j in range(n):
        x=4-2*cos(tau*j/n)-lam
        a,b,c,d=x*a-c-A,x*b-d-B,a,b
        A,B,C,D=x*A-C,x*B-D,A,B
    return (log(n)-log(abs(a+d))-.5*log(lam))/log(10)

def det_check(n,x):
    # The open-chain determinant and derivative directly in decimal.
    import decimal
    with decimal.localcontext() as ctx:
        ctx.prec=50
        D=decimal.Decimal
        a,b,da,db=D(1),D(0),D(0),D(0)
        diag=[D(2+4*sin(pi*j/n)**2)-D(x) for j in range(1,n)]
        for y in diag:
            a,b,da,db=y*a-b,a,y*da-db-a,da
        # det(open chain) * (-Schur derivative), from a and b.
        val=a+2*(db-b*da/a)
        return float(D(n).log10()-val.log10()-D(x).log10()/2)

rows=[]
for level in range(6):
    h=2**-level
    p=12*4**level
    for r in range(1,7):
        q=bound(p,r)
        q['h']=h
        if p%r==0 and q['n']>=4:
            q.update(sample(q['n']))
            if q['n']<=24:
                q['transfer_log10']=transfer_check(q['n'],q['lambda_sample'])
                assert abs(q['transfer_log10']-q['log10_sample_vx'])<1e-9
            if r==1:
                q['decimal_log10']=det_check(q['n'],q['lambda_sample'])
                assert abs(q['decimal_log10']-q['log10_sample_vx'])<1e-8
            assert q['log10_sample_vx']<=q['log10_component_upper']+1e-10
            assert q['L']<=q['lambda_sample']<=q['U']
            assert abs(q['schur_residual'])<1e-10
        rows.append(q)
        if r==1: print(q)
    print(p,max(x['log10_component_upper'] for x in rows if x['p']==p))
assert max(x['log10_component_upper'] for x in rows if x['p']==192)<log10(8e-8)
Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')
