from fractions import Fraction as Q
from math import isqrt
from itertools import permutations
# Outward rounding on a fixed rational mesh.
N=10**50
class I:
 def __init__(self,a,b=None):
  if b is None:b=a
  self.a=Q((Q(a)*N)//1,N);self.b=Q(-((-Q(b)*N)//1),N)
  assert self.a<=self.b
 def __add__(x,y):
  y=box(y);return I(x.a+y.a,x.b+y.b)
 __radd__=__add__
 def __neg__(x):return I(-x.b,-x.a)
 def __sub__(x,y):return x+-y
 def __rsub__(x,y):return y+-x
 def __mul__(x,y):
  y=box(y);t=[i*j for i in (x.a,x.b)for j in (y.a,y.b)]
  return I(min(t),max(t))
 __rmul__=__mul__
 def __truediv__(x,y):
  y=box(y);assert y.a>0
  return x*I(1/y.b,1/y.a)
 def __rtruediv__(x,y):return box(y)/x
 def root(x):return I(Q(isqrt(int(x.a*N*N)),N),Q(isqrt(int(x.b*N*N))+1,N))
 def __repr__(x):return '[%.16g, %.16g]'%(x.a,x.b)
def box(x):return x if isinstance(x,I)else I(x)
def trig(j,n):
 h=25*n
 c,s=I(1),I(0)
 for _ in range(j):c,s=((h*h-1)*c-2*h*s)/(h*h+1),(2*h*c+(h*h-1)*s)/(h*h+1)
 return c,s
def col(js,n,m,K):
 k=K/(n*n);J=1+K-k
 B=2*m*(m-2)
 b=(-(2*m+(m-2)*(m+2))/B+B/12)/25*(J+k/25)*(J+k/25)/J
 a=I(1)/12+k/(7500*J)-b
 v=[trig(j,n)for j in js];w=[trig(5*j,n)for j in js]
 y=[s*s for c,s in w];t=[2*(1-c)for c,s in w]
 h=[1+(a+b)*z-b*sum(y)for z in y]
 l=sum(2*k*(1-c)+J*t[i]*h[i]for i,(c,s)in enumerate(v))
 dl=[2*k*v[i][1]+10*J*s*(h[i]+c*((a+b)*t[i]-b*sum(t)))for i,(c,s)in enumerate(w)]
 u=m-2-l/25;r=2-l/25;v=m-l/25
 f=u*r*v/50;z=1-l*f
 g=f-l*(r*v+u*v+u*r)/1250
 return [(1-z*z).root()]+[g*j for j in dl]
def det(A):
 t=I(0)
 for p in permutations(range(4)):
  y=(-1)**sum(p[i]>p[j]for i in range(4)for j in range(i+1,4))
  for i,j in enumerate(p):y=y*A[i][j]
  t=t+y
 return t
if __name__=='__main__':
 m=I('4.00001235899840','4.00001235899843')
 K=I('.20890894205034','.20890894205036')
 for n in (4,8,16,32,64):
  A=[col(j,n,m,K)for j in [(1,2,4),(4,3,1),(2,4,1),(3,1,4)]]
  v=det(A)
  print(n,v)
  assert v.a*v.b>0
