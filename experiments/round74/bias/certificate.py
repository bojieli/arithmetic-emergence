"""Integer interval sign checks for the infinitesimal mode collision."""
from fractions import Fraction as F
S=10**30
def q(x):
    if isinstance(x,I):return x
    a=F(x)*S
    return I(int(a//1),-int(-a//1))
class I:
    def __init__(self,a,b):self.a,self.b=a,b
    def __neg__(self):return I(-self.b,-self.a)
    def __add__(self,y):
        y=q(y)
        return I(self.a+y.a,self.b+y.b)
    __radd__=__add__
    def __sub__(self,y):return self+-q(y)
    def __rsub__(self,y):return -self+q(y)
    def __mul__(self,y):
        y=q(y)
        t=[a*b for a in [self.a,self.b] for b in [y.a,y.b]]
        return I(min(t)//S,-(-max(t)//S))
    __rmul__=__mul__
    def __truediv__(self,y):
        y=q(y)
        assert y.a>0
        return self*I(S*S//y.b,-(-S*S//y.a))
    def __rtruediv__(self,y):return q(y)/self
    def show(self):return [self.a/S,self.b/S]
def bracket(a,b,f,positive):
    a=q(a);b=q(b)
    u=f(a)*positive;v=f(b)*positive
    assert u.b<0<v.a,(u.show(),v.show())
    return I(a.a,b.b)
def equation(r):
    y=(1-r)/(1+r)
    p=sum(2*y**(2*j+1)/(2*j+1) for j in range(40))
    e=2*y**81/(81*(1-y*y))
    return 25*(2+r-1/r)-I(q(p).a,q(p+e).b)/5
def certify():
    r=bracket('.4152454294640730','.4152454294640732',lambda x:equation(F(x.a,S)),1)
    u=25*r;v=25*(1/r-2)
    C=bracket('14.5069073046041','14.5069073046043',lambda z:(u+z+q('.2'))*(v+z+q('.2'))-625,1)
    eta=(u+C+q('.2'))/25
    def block(l):
        a,b,c,d=[[q(int(i==j)) for j in range(4)] for i in range(4)]
        for i in range(4):
            g=25*(1-r if i in (0,3) else 3-1/r)-C-q('.2')
            h=q('.2')*(1 if i in (0,3) else eta/r)*(1 if i<2 else -1)
            a,b,c,d=([(2-(g+l)/25)*a[j]+(h*c[j]/25 if j>=2 else 0)-b[j] for j in range(4)],a,
                     [(2-(g+C-l)/25)*c[j]+(h*a[j]/25 if j<2 else 0)-d[j] for j in range(4)],c)
        return a,b,[-x for x in c],[-x for x in d]
    def diff(l):
        a,b,c,d=block(l)
        return a[0]+b[1]-c[2]-d[3]
    l=bracket('.00030570929','.00030570931',diff,-1)
    a,b,c,d=block(l)
    coef=4*(a[2]*b[3]-a[3]*b[2]+c[0]*d[1]-c[1]*d[0]+a[2]*c[0]+a[3]*d[0]+b[2]*c[1]+b[3]*d[1])
    assert coef.b<0,coef.show()
    return dict(r=r.show(),C=C.show(),l=l.show(),collision_quadratic=coef.show())
if __name__=='__main__':print(certify())
