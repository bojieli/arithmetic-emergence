import sys
sys.path.insert(0,'../../round616/audit')
from exact import build,proj,f,g,s
from flint import arb,ctx
from fractions import Fraction as Q
from math import prod
ctx.prec=224
def roots(poly):
    v=[]
    for (a,b),mult in poly.intervals(eps=s.Rational(1,10**55)):
        assert mult==1 and a>=0 and b-a<s.Rational(1,10**50)
        v.append(arb(str(a/8)).union(arb(str(b/8))))
    assert len(v)==poly.degree()
    return v
def weights(N,rob):
    path=f'../../round628/response/w{N}_160_2_{int(rob)}.txt'
    w=[[int(i) for i in line.split()] for line in open(path)]
    assert len(w)==3 and all(len(row)==81 and not sum(row) for row in w)
    return w
S=10**18
t=list(range(0,161,2))
def certificate(N,levels,rob):
    w=weights(N,rob)
    leak=[]
    for i,row in enumerate(w):
        worst=arb(0)
        for j,k in enumerate(levels):
            if not j:cols=[t]
            else:
                a=k.sqrt()
                h=[(a*u).sin()/a for u in t]
                cols=[h]
                if rob:cols.append([(u*(u*a).cos()-v)/a for u,v in zip(t,h)])
            for m,col in enumerate(cols):
                z=sum(arb(a)*v for a,v in zip(row,col))/S-int(i==j and m==0)
                worst=worst.max(z.abs_upper())
        assert worst<arb('1e-12')
        leak.append(float(worst))
    print('leak',N,rob,leak)
    return w
def bootstrap(N,source,det,bits,shrink):
    m=Q(359,1000);M=Q(1) if N==125 else Q(14,10)
    R=Q(5,100000);T=160
    C=(Q(6,5) if shrink else 2)*R*T/N
    Y=(Q(7,2) if shrink else 4)*R
    z=(T*R/N+T*T*M/(2*N)*((1+C)*Y**2+Y**3/2))/C
    b=(R+T*M*((2*C+C*C)*Y+Q(3,2)*(1+C)*Y**2+Y**3/2))/(m*Y)
    assert max(z,b)<1
    stack=Q(25,10**6)
    peak=(Y+C)*det[1]*source[1]*3/10**6/R
    q=stack/2**bits
    assert peak<stack-q
    coeff=[Q(3,2),Q(-3,5),Q(1,10)]
    assert sum(coeff)==1 and all(sum(x*j**k for j,x in enumerate(coeff,1))==0 for k in [2,4])
    r=[(source[1]*j/10**6/R)**2 for j in range(1,4)]
    trunc=(Y+C)/R*prod(u/(1-u) for u in r)
    noise=q*sum(abs(x)*10**6/j for j,x in enumerate(coeff,1))/source[0]/det[0]
    print('pulse',N,bits,'closure/peak/trunc/noise',*map(float,(z,b,peak,trunc,noise)))
    return trunc+noise
def budget(N,w,err,rob,shift,ranktol=Q(1,20)):
    leakage=[]
    for row in w:
        eps=Q(1,10**12)
        if rob:eps=eps*(1+shift)+shift**2*sum(abs(x)*u**3 for u,x in zip(t,row))/(6*S)
        else:assert shift==0
        leakage.append(eps)
    b=N*(leakage[0]+err*Q(sum(map(abs,w[0])),S))
    assert b<1
    rankerr=[]
    for i in [1,2]:
        worst=N*(leakage[i]+N*leakage[0]+err*Q(sum(abs(x)+N*abs(y) for x,y in zip(w[i],w[0])),S))/(1-b)
        rankerr.append(worst)
        assert worst<ranktol
    print("raw rank error",*map(float,rankerr))
    out=[]
    for i,r in [(1,10),(2,14 if N==125 else 16)]:
        mag=max(sum(abs(x+sign*r*y) for x,y in zip(w[i],w[0])) for sign in [-1,1])
        out.append(2*N*(leakage[0]+leakage[i]/r+err*Q(mag,S*r))/(1-b))
    print('doubled',N,rob,float(shift),*map(float,out))
    return out
def run():
    for nw in [1,5]:
        N=125*nw
        p,K=build(nw)
        a=proj(p,K,f);b=proj(p,K,g)
        assert list(a[0,:])==[10,0,0,0] and list(b[0,:])==[14 if nw==1 else 16,0]
        levels=roots(p)
        shift=Q(1,10**6)
        assert all(z.sqrt()-y.sqrt()>arb("2e-6") for y,z in zip(levels[1:],levels[2:]))
        assert levels[1].sqrt()>arb('0.359001')
        assert levels[-1].sqrt()+arb('1e-6') < (arb('1') if nw==1 else arb('1.4').sqrt())
        W=[certificate(N,levels,r) for r in [False,True]]
        det=(Q(3,4),Q(5,4))
        e=bootstrap(N,(Q(1),Q(1)),det,24,False)
        assert e<Q(37,10**7)
        assert max(budget(N,W[0],e,False,0))<Q(24,10**5)
        for bits in [23,24]:
            e=bootstrap(N,(Q(3,4),Q(5,4)),det,bits,True)
            for r in [False,True]:
                x,y=budget(N,W[r],e,r,shift*r,Q(1,10) if bits==23 else Q(1,20))
                assert x<Q(2,1000)
                if N==625:assert y<Q(625,10**6)
if __name__=='__main__':run()
