from pairs import *
from math import cosh,acosh
def poly(r,t):return t**5-10*t**3+coef(r)*t
def critical(r):
 return sorted(abs(poly(r,sqrt(3+a*sqrt(9-coef(r)/5))))for a in (-1,1))
print('r target d1 d2 hops extra_weight_bound observed')
for r,tol in product([1,2],[.1,.01,.001,1e-6,1e-9]):
 c=critical(r)
 def e(d,C):return 2/(cosh(d*acosh(C/4))-1)
 def bound(d,f):return ((1+e(d,c[0]))*(1+e(f,c[1])))**2-1
 _,_,d,h=min((d+h,bound(d,h),d,h)for d in range(2,100,2) for h in range(2,40,2) if bound(d,h)<tol)
 w=max(abs(prod(1+(1-cos(t*pi*i/10000))/(cosh(t*acosh(F/4))-1) for t,F in zip((d,h),c))**2-1) for i in range(10001))
 print(r,tol,d,h,5*(d+h)-4,'%.9g'%bound(d,h),'%.9g'%w)
 assert w<tol
