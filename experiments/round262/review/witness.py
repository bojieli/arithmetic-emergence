"""Independent integer enclosure of R247 stationary resonances. Interval arithmetic adapted from R258."""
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
def sq(x):return x*x
def half(u,v):return 1+I('.5')*(sq(u*v)-sq(u+v))
def mode(d,k,v0,x):
    y=x*x
    c5=x*((16*y-20)*y+5)
    c4=8*y*(y-1)+1
    w=1+I(K)-k
    lam=2*d*(k*(1-x)+w*(1-c5))
    dl=-2*d*(k+w*((80*y-60)*y+5))
    u=u0-I('.04')*lam;v=v0-I('.04')*lam
    filt=1-I(Q(1,12)/(1+K))*lam
    blend=2*d*(I('.8')*(1-x)+I('.2')*(1-c4))
    a=(v*v-1)*u*u-2*u*v+1
    negb=u*(v*v-1)-v
    theta_cos=half(u,v)
    slope=I('.04')*(u+v)*(2-u*v)*dl
    return theta_cos,slope,u,a,negb,filt,lam,blend
def guess(d,k,alt):
    def scalar(x):
        lam=2*d*(k*(1-x)+(1+float(K)-k)*(1-x*((16*x*x-20)*x*x+5)))
        u=float(u0.mid())-.04*lam
        v=1+float(s.mid())-.04*lam
        return 1+((u*v)**2-(u+v)**2)/2
    def residual(x):return scalar(2*x*x-1)-2*scalar(x)**2+1
    low,high=(-.575,-.574)if alt else(.933,.944)if d==2 else(.963,.973)
    initial=residual(low)
    assert initial*residual(high)<0
    for _ in range(55):
        x=(low+high)/2
        if residual(x)*initial<0:high=x
        else:low=x
    return (low+high)/2
def bound(d,k,v0,x,wide):
    c,dc,u,a,b,t,l,m=mode(d,k,v0,x)
    h,dh,w,A,B,T,L,M=mode(d,k,v0,2*x*x-1)
    if not wide:return h-2*c*c+1
    assert min(c.l,h.l)>-S and max(c.h,h.h)<0
    assert min(b.l,B.l,t.l,T.l,l.l,L.l,m.l,M.l)>0
    slope=4*(x*dh-c*dc)
    assert slope.h<0 or slope.l>0
    # At resonance sin(theta_3)=-2c*sin(theta). Pairs represent Re + i sin(theta) * coefficient.
    sn2=1-c*c
    def prod(x,y):return (x[0]*y[0]-sn2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
    def conj(x):return x[0],-x[1]
    def plus(x,y):return x[0]+y[0],x[1]+y[1]
    def tri(x,y):return prod(prod(x,x),y)
    P=((a-c)*b.inv(),b.inv())
    W=((A-h)*B.inv(),-2*c*B.inv())
    X1=(u-P[0],-P[1]);Y1=(w-W[0],-W[1])
    pair=plus((I(1),I(0)),tri(X1,Y1))
    re,im0=plus(pair,prod(tri(P,W),conj(pair)))
    im=im0*sn2.sqrt()
    assert re.h<0 and im.h<0
    return [min(abs(slope.h),abs(slope.l)),-re.h,-im.h,min(t.l,T.l),min(b.l,B.l),min(c.l+S,h.l+S,-c.h,-h.h)]
def main():
    printed=half(u0,1+s)-1
    assert printed.h<0
    rows=[]
    for d in [2,3]:
        for drive,v0 in [('printed',1+s),('ideal',1+r.inv())]:
            tests=[]
            for n in range(1,257):tests.append((I(K/(n*n)),d==2 and n==1,'2e-12'))
            bins=256
            for i in range(bins):
                x=K/(256*256*bins)
                tests.append((I(I(i*x).l,I((i+1)*x).h),False,'1e-8'))
            lows=[]
            for k,alt,width in tests:
                x=I(str(guess(d,float(k.mid()),alt)))
                lo=x-I(width);hi=x+I(width)
                left=bound(d,k,v0,lo,False)
                right=bound(d,k,v0,hi,False)
                assert (left*right).h<0,(d,drive,k.mid(),x.mid(),left.mid(),right.mid())
                vals=bound(d,k,v0,I(lo.l,hi.h),True)
                lows.append(vals)
            keys=['abs_slope','minus_real','minus_imag','filter','minus_B','cos_margin']
            rows.append(dict(d=d,drive=drive,integers=256,tail_bins=bins,lower_scaled={key:str(min(v[i]for v in lows))for i,key in enumerate(keys)}))
    print(json.dumps(dict(scale=str(S),printed_zero_scaled=[str(printed.l),str(printed.h)],rows=rows),indent=2))
if __name__=='__main__':main()
