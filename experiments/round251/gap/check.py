from math import pi,tau,cos,sin,cosh,acosh,exp,gcd,log,sqrt
import cmath, ctypes as C,ctypes.util
from fractions import Fraction as F
import itertools
eigh=C.CDLL(C.util.find_library("lapack")).zheev_
def eig(q,r,x,y,w=1,h=0,vec=False):
 A=(C.c_double*(2*q*q))()
 for i in range(q):
  for j,c in [(1,w),(5,h)]:
   t=2*(i*q+i)
   A[t]+=2*c*cos(j*(y+tau*i*r/q))
   u=2*(i*q+(i+j)%q);v=2*(((i+j)%q)*q+i)
   A[u]+=c*cos(j*x);A[u+1]+=c*sin(j*x)
   A[v]+=c*cos(j*x);A[v+1]-=c*sin(j*x)
 I=C.c_int;ref=C.byref;info=I();E=(C.c_double*q)()
 eigh(b'V' if vec else b'N',b'U',ref(I(q)),A,ref(I(q)),E,(C.c_double*(6*q))(),ref(I(3*q)),(C.c_double*(3*q))(),ref(info))
 assert not info.value
 return (list(E),[[complex(A[2*(j*q+i)],A[2*(j*q+i)+1])for i in range(q)] for j in range(q)]) if vec else list(E)
def poly(r,t):
 return t**5-10*t**3+(15-10*cos(tau*r/5))*t
if __name__=='__main__':
 for q in (5,25):
  for r in range(1,q//2+1):
   if gcd(r,q)>1:continue
   a,b=[eig(q,r,t,t) for t in [0,pi/q]]
   gaps=[min(c,d)-max(x,y) for x,y,c,d in zip(a,b,a[1:],b[1:])]
   print(q,r,min(gaps),gaps.index(min(gaps)),min(abs(x-y)for x,y in zip(a,b)))
   if q==5: print(a,b)
