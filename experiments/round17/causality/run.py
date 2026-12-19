"""Step fronts in the linearized graph wave. Python 3 standard library."""
from math import pi, sin, cos, sqrt, gamma, exp, log, log2, tan, ceil, fsum, acosh
import json
from pathlib import Path

def step(j,t,safety=16,ramp=False):
    # Sum the Bessel tail by Miller recursion normalized by all even orders.
    x=2*j*t
    m=ceil(max(2*j,x)+safety*(2*j)**(1/3)+10)
    low=0.; cur=1.; den=0.; num=0.
    for k in range(m,0,-1):
        if not k%2:
            den+=2*cur
            if k>=2*j:
                if ramp:
                    s=k//2-j
                    r=j//4
                    wt=.5/r if s==0 else (2-.5/r if s==r else min(2.,2*s/r))
                else:wt=1 if k==2*j else 2
                num+=cur*wt
        low,cur=cur,2*k*cur/x-low
        if abs(cur)>1.e175:
            low*=1.e-160;cur*=1.e-160;num*=1.e-160;den*=1.e-160
    return num/(den+cur)

def crossing(fn,level,lo,hi):
    assert fn(lo)<level<fn(hi)
    for _ in range(37):
        mid=(lo+hi)/2
        if fn(mid)<level:lo=mid
        else:hi=mid
    return (lo+hi)/2

def airytail(x):
    # integrate Ai on [0,x] by the power series of y'' = x y
    a=[1/(3**(2/3)*gamma(2/3)),-1/(3**(1/3)*gamma(1/3)),0.]
    for k in range(3,48):a.append(a[k-3]/(k*(k-1)))
    return 1/3-fsum(c*x**(k+1)/(k+1) for k,c in enumerate(a))
def first_mass(j):
    # Bracket the first k=1 sector by cutting the discrete well on each side.
    p=12*j*j
    m=10*j
    V=[4*sin(pi*x/p)**2 for x in range(m+2)]
    def edge(cut):
        lo=0.;hi=2*pi/p*1.1
        def below(lam):
            v=2-lam
            for i in range(1,m+1):
                if v<=0:return False
                v=2+V[i]-lam-(2 if i==1 else 1)/v
            return v>cut
        assert below(lo) and not below(hi)
        for _ in range(48):
            mid=(lo+hi)/2
            if below(mid):lo=mid
            else:hi=mid
        return j*j*(lo+hi)/2
    bounds=(edge(1),edge(0))
    assert V[-1]*j*j>bounds[1]
    assert abs(bounds[1]-bounds[0])<2.e-8
    return bounds

def front(j,b,mass2,factor=8):
    # Exact evolution of spatial Fourier coefficients in a finite periodic box.
    N=factor*j
    def mode(i):
        k=pi*i/N
        w=-4*sin(2*k*j)/(N*tan(k)) if i else 1.
        K=mass2+4*(j*sin(k))**2
        if b==0:return w,sqrt(K),0.,1.,0.,0.
        B=1+b*b/2
        D=2*sqrt(B*B+b*b*K)
        yp=K+B+D/2
        ym=K*(K+2)/yp
        return w,sqrt(ym),sqrt(yp),(yp-K)/D,(K-ym)/D,b*K/D
    factors=[mode(i) for i in [0,*range(1,N//2,2)]]
    if b==0:
        return lambda t:(0.,fsum(w*cos(a*t) for w,a,*_ in factors))
    def solve(t):
        u=v=0.
        for w,a,c,l,r,s in factors:
            v+=w*(l*cos(a*t)+r*cos(c*t))
            if s:u+=w*s*(sin(c*t)/c-sin(a*t)/a)
        return u,v
    return solve

def norm(y):return sqrt(y[0]*y[0]+y[1]*y[1])
def main():
    neutral=[]; mixed=[];masses=[]
    predicted={name:crossing(lambda x:-airytail(2*x),-level,0,1.5) for level,name in ((.01,'one'),(.1,'ten'))}
    print('Airy coefficients',predicted)
    eta=acosh(1/.9)-sqrt(1-.9**2)
    for j in [16,32,64,128,256,512,1024,2048,4096]:
        vals=[step(j,t) for t in (.9,1.)]
        dif=max(abs(step(j,t,24)/v-1) for t,v in zip((.9,1.),vals))
        row=dict(j=j,at90=vals[0],at1=vals[1],miller_rel=dif,
                 rate=-log(vals[0])/(2*j),expected_rate=eta)
        for level,name in ((.01,'one'),(.1,'ten')):
            time=crossing(lambda t:step(j,t),level,.65,1.)
            row[name]=time
            row[name+'_scaled']=(1-time)*j**(2/3)
        if neutral:row['order']=log2((1-neutral[-1]['ten'])/(1-row['ten']))
        row['ramp']=crossing(lambda t:step(j,t,ramp=True),.1,.8,1.125)
        assert abs(step(j,row['ramp'],24,ramp=True)-.1)<1e-9
        print('ramp',j,row['ramp'])
        neutral.append(row)
        print('neutral',j,row['at90'],row['at1'],row['ten'],row['ten_scaled'],row.get('order'))
        if j>1024:continue
        lower,upper=first_mass(j)
        masses.append(dict(j=j,p=12*j*j,lower=lower,upper=upper))
        for b in [0,-4]:
            for r,mu in [(0,0.),(1,(lower+upper)/2)]:
                f=front(j,b,mu)
                n=lambda t:norm(f(t))
                time=crossing(n,.1,.65,1.)
                h=front(j,b,mu,16)
                box=max(norm(tuple(a-c for a,c in zip(f(t),h(t)))) for t in [.9,time,1.])
                u,v=f(1.)
                check=abs(time-row['ten']) if not b and not r else None
                if check is not None:assert check<1.e-10
                # Verify below-threshold samples and the sign in the front interval.
                early=max(n(i*time/64) for i in range(64))
                assert early<.1 and box<1.e-10
                mixed.append(dict(j=j,b=b,harmonic=r,mass2=mu,ten=time,ten_scaled=(1-time)*j**(2/3),
                                  at1=n(1.),u=u,v=v,at90=n(.9),early_max=early,
                                  matched=check,box_change=box))
                if j==1024:print(mixed[-1])
    print('maxes',max(r['miller_rel'] for r in neutral),max(s['box_change'] for s in mixed))
    print('mass',masses)
    assert abs(neutral[-1]['order']-2/3)<.005
    assert abs(neutral[-1]['at1']-1/3)<.001
    assert max(r['miller_rel'] for r in neutral)<1.e-11
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(airy=predicted,neutral=neutral,mixed=mixed,masses=masses),indent=2)+'\n')
if __name__=='__main__':main()
