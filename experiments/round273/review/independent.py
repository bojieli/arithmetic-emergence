"""R273. Outward fixed-point interval audit via twisted 4x4 inversions. Interval class from R262."""
from fractions import Fraction as Q
from math import isqrt
from decimal import Decimal as D,getcontext
import json
getcontext().prec=135
# Endpoints in units 10^-65. Endpoints of inputs are enclosed exactly.
S=10**65
class I:
 def __init__(self,l,h=None):
  if h is None:
   x=Q(l)*S
   self.l=x.numerator//x.denominator
   self.h=-((-x.numerator)//x.denominator)
  else:self.l,self.h=l,h
  assert self.l<=self.h
 def __add__(self,y):
  if not isinstance(y,I):y=I(y)
  return I(self.l+y.l,self.h+y.h)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l)
 def __sub__(self,y):return self+-y
 def __rsub__(self,y):return -self+y
 def __mul__(self,y):
  if not isinstance(y,I):y=I(y)
  p=[x*z for x in (self.l,self.h)for z in (y.l,y.h)]
  return I(min(p)//S,-(-max(p)//S))
 __rmul__=__mul__
 def inv(self):
  assert self.l>0
  return I(S*S//self.h,-(-S*S//self.l))
 def sqrt(self):
  assert self.l>0
  return I(isqrt(self.l*S),isqrt(self.h*S)+1)
 def mid(self):return D(self.l+self.h)/D(2*S)
def logbound(x):
 z=(x-1)/(x+1)
 n=80
 y=sum(2*z**(2*j+1)/(2*j+1) for j in range(n))
 return I(I(y).l,I(y+2*z**(2*n+1)/((2*n+1)*(1-z*z))).h)
import math
K=Q('.20890894205034952')
xlog=logbound(Q(2))
r=1+I('.008')*(6*xlog+logbound(Q('84.79318771573914')/64)-4)
s=1+I('.008')*(5*xlog+logbound(Q('35.209983648649875')/32)-4)
u0=1+r
from itertools import permutations
from pathlib import Path
def C(a,b=0):return a if isinstance(a,I)else I(a),I(b)
def plus(*args):return sum(x[0] for x in args),sum(x[1] for x in args)
def prod(*args):
    a,b=args[0]
    for x,y in args[1:]:a,b=a*x-b*y,a*y+b*x
    return a,b
def scale(c,y):return (c*y[0],c*y[1])
def conj(x):return x[0],-x[1]
def sqnorm(z):return z[0]*z[0]+z[1]*z[1]
def div(v,w):return scale(sqnorm(w).inv(),prod(v,conj(w)))
def absl(x):return max(x.l,-x.h,0)
def absh(x):return max(-x.l,x.h)
def cosine(x):
    # |x| < .5, alternating through x^40, next term < 2^-42/42!
    assert absh(x)*2<S
    y=-x*x;term=I(1);f=term
    for i in range(1,21):
        term=term*y*I(Q(1,2*i*(2*i-1)))
        f+=term
    tail=I(Q(1,2**42*math.factorial(42))).h
    return f+I(-tail,tail)
def ops(n,x):
    w,flag=x
    a=1-(1-2*flag)*cosine(w)
    b=1-(1-2*flag)*cosine(5*w)
    c=1-cosine(4*w)
    l=6*I(K/n**2)*a+6*I(1+K-K/n**2)*b
    return (l,6*I(K/(5*n**2))*(4*a+c),1-l*I(1/(12*(1+K))))
def coeff(l,ideal):
    u=u0-I('.04')*l
    v=1+(r.inv() if ideal else s)-I('.04')*l
    c=1+I('.5')*((u*v)*(u*v)-(u+v)*(u+v))
    return u,v,c
def wave(o,ideal):
    u,v,c=coeff(o[0],ideal)
    assert c.l>-S and c.h<S
    a=u*u*(v*v-1)-2*u*v+1
    b=u*(v*v-1)-v
    assert b.l>0
    rho=(c,-(1-c*c).sqrt())
    p=scale(b.inv(),plus(C(a),scale(-1,rho)))
    x=plus(C(u),scale(-1,p))
    return rho,[C(1),x,prod(rho,p,conj(x)),prod(rho,p)]
def plusp(x,y):return x[0]+y[0],x[1]^y[1]
def modes(n,k,ideal):
    q=I('.2')*I(3*n*n).sqrt().inv()
    if n==63:p=[(q,0),(-q,0),(-k,1),(k,1)]
    else:p=[(q,0),(q,0),(-k,1),(k-2*q,1)]
    assert p[3][0].l>0
    o=[ops(n,t)for t in p]
    assert min(t.l for x in o for t in x)>0
    m=[wave(t,ideal)for t in o]
    a=prod(*[x[0]for x in m])
    assert a[0].l>0
    return p,o,m,a[1]
def refine(n,ideal,lo,hi):
    # Work directly with the imaginary part of the full product at the two ends.
    l,r=I(lo).l,I(hi).h
    a=modes(n,I(l,l),ideal)[-1];b=modes(n,I(r,r),ideal)[-1]
    assert a.h<0<b.l
    for _ in range(46):
        z=(l+r)//2
        x=modes(n,I(z,z),ideal)[-1]
        if x.h<0:l=z
        else:
            assert x.l>0
            r=z
    return I(l,r)
perms=[(p,(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))) for p in permutations(range(4))]
def det(M):
    p=[]
    for perm,sign in perms:
        a=[M[i][j]for i,j in enumerate(perm)]
        if None not in a:p.append(scale(sign,prod(*a)))
    return plus(*p)
def pair(n,p,o,m,i,j,ideal):
    a=ops(n,plusp(p[i],p[j]))
    u,v,_=coeff(a[0],ideal)
    rho=prod(m[i][0],m[j][0]);one=C(1)
    mat=[[C(-u),one,None,conj(rho)],[one,C(-v),one,None],[None,one,C(-v),one],[rho,None,one,C(-u)]]
    D=det(mat)
    assert absl(D[0])>0 and absl(D[1])==0
    # Factor out K_ij and the positive tick factor .04 from the RHS.
    f=[prod(x,y)for x,y in zip(m[i][1],m[j][1])]
    y=[]
    for col in range(4):
        mat2=[row[:col]+[f[h]]+row[col+1:]for h,row in enumerate(mat)]
        y.append(div(det(mat2),D))
    ks=[I('.32')*o[i][2]*o[j][2]*a[2]*(o[i][t]+o[j][t]+a[t])for t in (0,1)]
    return f,y,ks,absl(D[0])
def case(row):
    n=row['n'];ideal=row['ideal']
    k=refine(n,ideal,*row['beta'])
    p,o,m,y=modes(n,k,ideal)
    assert absl(y)==0
    A={(i,j):pair(n,p,o,m,i,j,ideal) for i in range(4)for j in range(i+1,4)}
    def block(i,j,l,h,which):
        f,_,B,_=A[i,j];_,y,C,_=A[l,h]
        return scale(I('.005')*B[which]*C[which],plus(*[prod(t,u)for t,u in zip(f,y)]))
    out=dict(n=n,ideal=ideal,det_lower= str(min(z[3]for z in A.values())))
    for w,key in enumerate(['weights','blend']):
        terms=[]
        for j in [1,2,3]:
            l,h=[k for k in [1,2,3]if k!=j]
            a=block(0,j,l,h,w);b=block(l,h,0,j,w)
            assert all(absl(x-y)==0 for x,y in zip(a,b))
            terms.append(a)
        assert all(x.l>0 and y.l>0 for x,y in terms)
        re,im=plus(*terms)
        assert 100000*terms[0][1].l>99998*im.h
        assert im.l>0
        for low,high in row[key]:
            assert I(low).l<=im.l and im.h<=I(high).h
        # Complete complex margin from lower imaginary component and triangle inequality.
        ratio=Q(im.l,sum(absh(u)+absh(v)for u,v in terms))
        out[key]=dict(soft_share_lower=float(Q(terms[0][1].l,im.h)),terms=[[str(t.mid())for t in a]for a in terms],lower=str(im.l),upper=str(im.h),ratio_lower=float(ratio))
    return out
def upper(ideal):
    u,v,c=coeff(I(12*(1+K)),ideal)
    assert u.l>0 and v.l>0 and (u*v).l>2*S and c.l>-S
    _,_,x=coeff(I((1+K)/4096),ideal)
    assert (x+c).l>0
    return str((x+c).l)
if __name__=='__main__':
    hits=json.load(open('../../round267/quartic/certified.json'))['hits']
    assert {(row['n'],row['ideal'])for row in hits}=={(n,x)for n in range(32,64)for x in (True,False)} and len(hits)==64
    result=dict(scale=str(S),margins=[upper(z)for z in (True,False)],rows=[case(h)for h in hits])
    print(json.dumps(result,indent=1))
