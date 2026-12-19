"""Outward interval bounds in integer multiples of 10^-18."""
from math import isqrt
from fractions import Fraction
U=10**18
class I:
    def __init__(self,x,y=None):
        if y is not None:self.l,self.u=x,y
        else:
            z=Fraction(str(x))*U
            assert z.denominator==1
            self.l=self.u=int(z)
    def __add__(self,o):
        o=real(o)
        return I(self.l+o.l,self.u+o.u)
    __radd__=__add__
    def __neg__(self):return I(-self.u,-self.l)
    def __sub__(self,o):return self+-real(o)
    def __rsub__(self,o):return -self+o
    def __mul__(self,o):
        o=real(o)
        p=[x*y for x in [self.l,self.u] for y in [o.l,o.u]]
        return I(min(p)//U,-(-max(p)//U))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=real(o)
        assert o.l>0
        return self*I(U*U//o.u,-(-U*U//o.l))
    def __pow__(self,p):
        if p==2:return self*self
        return (self**(p-1))*self
    def root(self):
        return I(isqrt(max(0,self.l*U)),1+isqrt(self.u*U))
    def show(self):return [str(self.l),str(self.u)]
def real(a):return a if isinstance(a,I) else I(a)
class Z:
    def __init__(self,x,y=0): self.x,self.y=real(x),real(y)
    def __add__(self,z):
        if not isinstance(z,Z):z=Z(z)
        return Z(self.x+z.x,self.y+z.y)
    def __neg__(self):return Z(-self.x,-self.y)
    def __sub__(self,z):return self+-z
    def __mul__(self,z):
        if not isinstance(z,Z):z=Z(z)
        return Z(self.x*z.x-self.y*z.y,self.x*z.y+self.y*z.x)
    def __abs__(self):return (self.x**2+self.y**2).root()
def certify(r,s):
    pi=I(3141592653589793238,3141592653589793239)
    a=I(.1);B=r*pi/6;b=(a+(a*a+B*B).root())/2
    O=(1+a+2*b+s*B*B).root()
    p,t=[(r+k)*pi/6 for k in (1,-1)]
    C,D=[(a*b+x*x/4).root() for x in (p,t)]
    u,v=[2*c+s*(x*x-B*B)-2*b-a for c,x in [(C,p),(D,t)]]
    if r==1 and s==1:
        shift=(u-v)/(4*O)
        margin=(u+v)/2-shift*shift-a
        assert margin.l>I(.065).u
        return dict(shift=shift.show(),margin=margin.show())
    z=Z(.143,.03155) if r==1 else Z(.42582,.025365)
    R=I(.01)
    S2=4*C*D/((C+D)**2)
    x=-z*(2*O)-z*z+u
    y=z*(2*O)-z*z+v
    P=-z*2-2*O
    Q=-z*2+2*O
    X=abs(x)+abs(P)*R+R*R
    Y=abs(y)+abs(Q)*R+R*R
    L=abs(x*Q+y*P)*R-abs(x*y-a*a*S2)-abs(P*Q-x-y)*R**2-abs(P+Q)*R**3-R**4
    norm=(X**2+Y**2+2*a*a*S2).root()
    H=min([4*C-X,4*D-Y],key=lambda t:t.l)-a
    correction=a*a*(1-S2)/H
    assert H.l>0 and (L/norm).l>correction.u
    return dict(L=L.show(),norm=norm.show(),singular_bound=(L/norm).show(),gap=H.show(),correction=correction.show())
