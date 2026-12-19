from probe import *
from certify import root,iv,Interval,D
from fractions import Fraction as Q
S=10**18
def exactlevels(nw):
    a,b,c=spectrum(root)
    base=[iv(k) for k in a+b[1:]+c[1:]]
    allv=base+([v+d for v in base for d in a[1:3]] if nw==5 else [])
    out=[]
    for z in sorted(allv,key=lambda z:z.l):
        # Coalesce duplicate enclosures by union so every original expression remains covered.
        if not out or out[-1].h<z.l:out.append(z)
        else:out[-1]=Interval(out[-1].l,max(z.h,out[-1].h))
    assert len(out)==len(levels(nw))
    return out
def sincos(x):
    from math import factorial
    y=x/1024
    assert 0<=y.l and y.h<D
    f=iv(1);s=iv(0);c=iv(0)
    for i in range(33):
        p=f*((-1)**(i//2))/factorial(i)
        if i%2:s+=p
        else:c+=p
        f*=y
    err=(D+factorial(33)-1)//factorial(33)
    s+=Interval(-err,err);c+=Interval(-err,err)
    for i in range(10):s,c=2*s*c,c*c-s*s
    return s,c
def report(nw,T=160,step=2,robust=False):
    N=125*nw
    e=exactlevels(nw)
    assert e[1].l*10**6>359**2*D and e[-1].h*10<(10 if nw==1 else 14)*D
    t,W=weights(nw,T,step,robust)
    w=[[round(float(k)*S) for k in row] for row in W]
    for row in w:row[0]=-sum(row[1:])
    np.savetxt(f'w{N}_{T}_{step}_{int(robust)}.txt',np.array(w,dtype=object),fmt='%d')
    H=[[iv(int(k)) for k in t]]
    dr=[]
    for level in e[1:]:
        omega=root(level)
        s,c=zip(*(sincos(int(k)*omega) for k in t))
        f=[u/omega for u in s];H.append(f)
        if robust:dr.append([(int(k)*z-v)/omega for k,z,v in zip(t,c,f)])
    H+=dr
    leakage=[]
    for i,row in enumerate(w):
        assert sum(row)==0
        eps=0
        for j,col in enumerate(H):
            v=sum(a*b for a,b in zip(row,col))/S-int(i==j)
            eps=max(eps,abs(v.l),abs(v.h))
        leakage.append(Q(eps,D))
    print('certificate',N,T,step,robust,'max leakage',float(max(leakage)))
    noise=Q(1,10**7)
    if robust:
        # Bound second derivative of sin(ωt)/ω by the integral of u²,
        # 0<=u<=t. Allow independent 10−6 absolute errors on positive ω.
        shift=Q(1,10**6)
        leakage=[a*(1+shift)+sum(abs(c)*int(k)**3 for c,k in zip(row,t))*shift**2/(6*S) for a,row in zip(leakage,w)]
    b0=N*(leakage[0]+noise*Q(sum(map(abs,w[0])),S))
    assert b0<1
    for j,r in enumerate(map(int,ranks(nw)),1):
        mag=max(sum(abs(a+sign*r*b) for a,b in zip(w[j],w[0])) for sign in (-1,1))
        err=N*(leakage[0]+leakage[j]/r+noise*Q(mag,S*r))/(1-b0)
        assert err<Q(10,10**6)
        if T==160 and not robust:
            eta=Q(37,10**7)
            b=N*(leakage[0]+eta*Q(sum(map(abs,w[0])),S))
            bnd=N*(leakage[0]+leakage[j]/r+eta*Q(mag,S*r))/(1-b)
            assert b<1 and 2*bnd<Q(24,10**5)
            print(' 24bit finite pulse bound',j,float(bnd),'doubled',float(2*bnd))
        print(' band',j,'normalized bound',float(err),'twice',2*float(err))
if __name__=='__main__':
 for nw in (1,5):
    report(nw)
    report(nw,96)
    report(nw,160,2,True)
