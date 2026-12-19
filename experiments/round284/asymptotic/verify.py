from coefficients import I,D,Z,c,calc,t,op,plus,wave
import decimal as dc, json,math
from pathlib import Path
dc.getcontext().prec=74
def midpoint(z):return (z.l+z.h)/2
def arctan_inv(m):
    x=I(1)/m
    s=sum(((-1)**j)*x**(2*j+1)/(2*j+1) for j in range(48))
    e=(x**97/97).h
    return s+I(e.copy_negate(),e)
PI=16*arctan_inv(5)-4*arctan_inv(239)
def angle(z):
    # z is exp(-i theta)
    x=-z.b
    assert x.l>0 and x.h<D('.15')
    term=x;total=x
    for k in range(1,18):
        term=term*x*x*(2*k-1)**2/(2*k*(2*k+1))
        total+=term
    bound=(x**37/(1-x*x)).h
    theta=total+I(D(0),bound)
    if z.a.l>0:return theta
    assert z.a.h<0
    return PI-theta
def conjugate(z):return Z(z.a,-z.b)
def mag(z):return (abs(z.a)**2+abs(z.b)**2).sqrt()
def bracket(n,ideal):
    f=lambda x:calc(n,I(x),ideal)
    x=D(str(t.beta(n)))-D('1e-12');y=x+D('2e-12')
    l=midpoint(f(x));r=midpoint(f(y))
    for _ in range(3):
        x,y=y,y-(y-x)*r/(r-l)
        l,r=r,midpoint(f(y))
    z=I(y-D('1e-24'),y+D('1e-24'))
    assert (f(z.l)*f(z.h)).h<0
    return z
def test(n,ideal,blend):
    B=bracket(n,ideal)
    q,p,M,pairs,K=calc(n,B,ideal,blend)
    thetas=[angle(w[0]) for w in M]
    full=Z(0);terms=[]
    for (l,h),(Y,gap) in pairs.items():
        i,j=[u for u in range(4) if u not in (l,h)]
        A=thetas[i]+thetas[j];w=K(p[i],p[j])
        b,X=wave(plus(p[l],p[h]),n,ideal);theta=angle(b)
        z=X[3]/b
        assert z.b.l>0
        prev=Y[3]/(M[l][0]*M[h][0])
        dp=(prev-Y[0]*conjugate(z))/(z-conjugate(z))
        dm=Y[0]-dp
        def coupling(U):
            return sum(x*y*u for x,y,u in zip(M[i][1],M[j][1],U))*w
        full+=coupling(Y)*A
        for sign in (1,-1):
            H=coupling(X if sign>0 else [conjugate(v) for v in X])*(dp if sign>0 else dm)*(A+sign*theta)
            r=M[i][0]*M[j][0]*(b if sign>0 else conjugate(b))
            phasegap=mag(r-1)/2
            assert phasegap.l>0
            terms.append(((l,h),sign,H,phasegap))
        if (l,h)==(0,1):beat=theta-2*thetas[0]
    assert beat.h<0 and full.b.l>0
    others=I(0);asym=I(0);slow=Z(0)
    for k,sign,H,gap in terms:
        h=H/full
        asym+=mag(h)/gap
        if k==(0,1) and sign==1:slow+=h
        elif k==(2,3) and sign==-1:slow+=conjugate(h)
        else:others+=mag(h)
    err=mag(slow-1)+abs(beat)/2+others
    return dict(n=n,ideal=ideal,blend=blend,beta=c.enc(B),beat=c.enc(beat),scaled=c.enc(-beat*n**3),sinc=c.enc(err),asym=c.enc(asym),positive=c.enc(full.b))
if __name__=='__main__':
    out=[test(n,ideal,b) for n in range(32,63) for ideal in (True,False) for b in (0,1)]
    Path('verified.json').write_text(json.dumps(out,indent=2)+'\n')
    for b in (0,1):
        for k in ('sinc','asym','scaled'):
            print(b,k,max(D(x[k][1]) for x in out if x['blend']==b))
