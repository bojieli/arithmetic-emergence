from fractions import Fraction as F
from math import comb
from graph import weights,nodes
class Interval:
 def __init__(self,l,h=None):
  if isinstance(l,Interval):self.l,self.h=l.l,l.h
  else:self.l=F(l);self.h=F(h if h is not None else l)
  assert self.l<=self.h
 def __add__(self,y):
  y=Interval(y);return Interval(self.l+y.l,self.h+y.h)
 __radd__=__add__
 def __neg__(self):return Interval(-self.h,-self.l)
 def __sub__(self,y):return self+-Interval(y)
 def __rsub__(self,y):return -self+y
 def __mul__(self,y):
  y=Interval(y);v=(self.l*y.l,self.l*y.h,self.h*y.l,self.h*y.h)
  return Interval(min(v),max(v))
 __rmul__=__mul__
 def __truediv__(self,y):
  y=Interval(y);assert y.l>0
  return self*Interval(1/y.h,1/y.l)
 def __rtruediv__(self,y):return Interval(y)/self
class P:
 def __init__(self,c):
  self.c=c.c if isinstance(c,P)else [Interval(x)for x in (c if isinstance(c,list)else [c])]
 def __add__(self,y):
  y=P(y);n=max(len(self.c),len(y.c));v=[Interval(0)]*n
  for A in (self,y):
   for i,x in enumerate(A.c):v[i]+=x
  return P(v)
 __radd__=__add__
 def __neg__(self):return P([-x for x in self.c])
 def __sub__(self,y):return self+-P(y)
 def __rsub__(self,y):return -self+y
 def __mul__(self,y):
  y=P(y);v=[Interval(0)]*(len(self.c)+len(y.c)-1)
  for i,x in enumerate(self.c):
   for j,a in enumerate(y.c):v[i+j]+=x*a
  return P(v)
 __rmul__=__mul__
 def __pow__(self,n):
  v=P(1)
  for i in range(n):v=v*self
  return v
 def d(self):return P([i*x for i,x in enumerate(self.c)if i])
 def eval(self,x):
  a=Interval(0)
  for b in self.c[::-1]:a=a*x+b
  return a
def confirm(name,p,a,b,drop=0,parts=1):
 # Polynomial p/x^drop has positive Bernstein coefficients on every subinterval.
 a,b=F(a),F(b);N=len(p.c)-drop-1
 assert all(x.l<=0<=x.h for x in p.c[:drop])
 v=[x.l for x in p.c[drop:]]
 mins=[]
 for j in range(parts):
  z=a+j*(b-a)/parts;h=(b-a)/parts
  w=[h**i*sum(v[k]*comb(k,i)*z**(k-i)for k in range(i,N+1)) for i in range(N+1)]
  coeff=[sum(w[i]*F(comb(k,i),comb(N,i))for i in range(k+1))for k in range(N+1)]
  mins.append(min(coeff))
 print(name,N,drop,parts,float(min(mins)))
 assert min(mins)>0 or (name=="spatial_upper" and min(mins)==0)
def log(x):
 a=(F(x)-1)/(F(x)+1);assert 0<=a<=F(1,3)
 v=2*sum(a**(2*i+1)/(2*i+1)for i in range(18))
 return Interval(v,v+2*a**37/(37*(1-a*a)))
eta=1+(6*log(2)+log(F('84.79318771573914')/64)-4)/125
m=2+eta+1/eta
print('m',float(m.l),float(m.h))
assert F('4.000012358998414')<m.l<m.h<F('4.000012358998417')
m=Interval('4.000012358998414','4.000012358998417')
Q0=2*m*(m-2);Q1=-2*m-(m-2)*(m+2);Q2=2*m
bt=(Q1/Q0+Q0/12)/25;ct=(Q2/Q0+Q1/6+Q0*Q0/90)/625
t=P([0,1]);f=t+t*t*F(1,12)+t**3*F(1,90)
C=1-t**4*F('.000473088')-t**5*F('.000060555264')-t**6*F('.00000999161856')
R=F('.0473088')
# prove interpolation norm by comparing at seven exact T samples.
for x in range(7):
 S=[2,2-x]
 for j in range(2,7):S.append((2-x)*S[-1]-S[-2])
 c=sum(a*a for a in weights)+sum(a*b*S[i-j]for i,a in enumerate(weights)for j,b in enumerate(weights[:i]))
 assert C.eval(x).l==c
assert [a*(1-5*j)for a,j in zip(weights,nodes)]==[R*b for b in [-1,6,-15,20,-15,6,-1]]
g=F('.18')
A=f*(C*C-C*t**6*(g*R*R/25))-t*(1-t*F(1,4))*(f.d()*C-C.d()*g)**2
confirm('spatial_lower',A,0,4,4)
# [P(4)−P(T)]/(4−T) by elementary factorization
upper=(1+(4+t)*F(1,12)+(16+t*4+t*t)*F(1,90))*220-t*25*f.d()**2
confirm('spatial_upper',upper,0,4)
L=t-t**2*bt+t**3*(2*bt*bt-ct)-t**4*F(1,25000)
U=L*F(1,25)
z=1-U*(P(m-2)-U)*(2-U)*(P(m)-U)*F(1,2)
A=(1-z*z)*Q0
# analytic Taylor identity kills terms through Y^3 in the lower condition
confirm('temporal_lower',A-z.d()**2*t*100,0,21,4,4)
confirm('temporal_upper',A-z.d()**2*((P(F('24.43'))-t)*275+21),21,'24.43',0,4)
confirm('lambda_positive',P(L.c[1:]),0,'24.43')
confirm('lambda_ceiling',13-L,0,'24.43',0,6)
