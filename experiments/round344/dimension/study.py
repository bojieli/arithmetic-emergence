from fractions import Fraction as F
from math import *
K=.20890894205034952
B=1+K
eta=1+.04*(.2*log(84.79318771573914)-.8)
m=2+eta+1/eta
Q0=2*m*(m-2);Q1=-2*m-(m-2)*(m+2);Q2=2*m
b=(Q1/Q0+Q0/12)/25
c=(Q2/Q0+Q1/6+Q0**2/90)/625
a=2*b*b-c
J=list(range(-3,4))
w=[prod((F(1,5)-k)/(j-k) for k in J if j!=k) for j in J]
assert all(sum(x*j**i for x,j in zip(w,J))==F(1,5)**i for i in range(7))
def y(p,n):
 t=2-2*cos(5*p)
 return B*t*(1+t*(1/12+t/90))+K/n**2*(2-2*sum(float(x)*cos((1-5*j)*p) for x,j in zip(w,J)))
def z(x):
 t=x/25
 return 1-x*.02*(m-2-t)*(2*m-(m+2)*t+t*t)
def f(x,h=4e-5):return x*(1+x*(-b+x*(a-x*h)))
def fp(x,h=4e-5):return 1+x*(-2*b+x*(3*a-4*h*x))
def root(fun,lo=0.,hi=34.):
 assert fun(lo)>0>fun(hi)
 for _ in range(70):
  mid=(lo+hi)/2
  if fun(mid)>0:lo=mid
  else:hi=mid
 return mid
H=33.
for deg in range(3,30):
 u=[1-2*b*H*j/deg+3*a*H**2*comb(j,2)/comb(deg,2)-.00016*H**3*comb(j,3)/comb(deg,3) for j in range(4)]+[.01]*(deg-3)
 if min(u)>0 and sum(u)*H/(deg+1)<14.4:break
integ=[0.]
for qi in u:integ.append(integ[-1]+H*qi/(deg+1))
def poly(x):
 t=x/H
 return sum(r*comb(deg+1,j)*t**j*(1-t)**(deg+1-j) for j,r in enumerate(integ))
U=B*(4+16/12+64/90)+4*K
r=root(fp)
if __name__=='__main__':
 print('b,a,upper,4x',b,a,U,U*4)
 print('turning, peak, zero',r,f(r),root(f,.2))
 print('coeffs',deg,u,integ[-1])
 print('z14.4 z14.6',z(14.4),z(14.6))
 for n in [1,4,16,10**9]:
  print('n, ypi, 4d, lambda, cos, cmax',n,y(pi,n),4*y(pi,n),f(4*y(pi,n)),z(f(4*y(pi,n))),f(4*y(pi,n),0)/(4*y(pi,n))**4)
 for x in (19.,20.,21.,22.):print('cmin',x,(f(x,0)-14.6)/x**4)
 for h in (.000025,.000026,.000027,.000028):
  rr=root(lambda x:fp(x,h));print(h,rr,f(rr,h),f(4*U,h),f(4*y(pi,1),h))
def verify():
 def pad(a):return a+[0]*(7-len(a))
 u,v=pad([F(1)]),pad([F(1),F(-1,2)])
 p=[u,v]
 for i in range(5):
  d=[2*x-y for x,y in zip(v,u)];d=[x-y for x,y in zip(d,[0]+v[:-1])]
  p.append(d);u,v=v,d
 q=[int(i==0)-sum(x*y*p[abs(j-k)][i] for x,j in zip(w,J) for y,k in zip(w,J)) for i in range(7)]
 print('1-|f|^2',q)
 assert q[:4]==[0]*4 and min(q[4:])>0
 assert 1-sum(v*4**i for i,v in enumerate(q))>F(77,100)
 assert sum(i*v*4**(i-1) for i,v in enumerate(q))<.261
 assert 2*K*sum(float(abs(x))*abs(1-5*j) for x,j in zip(w,J))<1.266
 assert deg==8 and min(globals()['u'])>=.01
 for i,coeff in enumerate([0.,1.,-b,a,-.00004]):
  actual=sum(integ[j]*comb(deg+1,j)*comb(deg+1-j,i-j)*(-1)**(i-j)/H**i for j in range(i+1))
  assert abs(actual-coeff)<1e-13
 stop=root(lambda x:z(x)+1,14.4,14.6)
 print('first stop',stop)
 for h in [4e-5,2.59e-5]:
  rr=root(lambda x:fp(x,h)); print('h, turn, peak, z, lambda(4U)',h,rr,f(rr,h),z(f(rr,h)),f(4*U,h))
  assert f(rr,h)<stop
  assert (f(4*U,h)>0)==(h<4e-5)
 lower=root(lambda x: f(root(lambda t:fp(t,x)),x)-stop,2.5e-5,2.7e-5)
 for d in (3,4,5):
  x=d*y(pi,1)
  print('dimension, required h above, below',d,lower,f(x,0)/x**4)
if __name__=='__main__':verify()
if __name__=='__main__':
 for d in (2,3,4):
  x=d*y(pi,1)
  print('D, h_ceiling_for_positive_slope_at_top(n=1)',d,fp(x,0)/(4*x**3))
 for h in (2.59e-5,4e-5,5.8e-5):
  print('h, turn, derivative at 2D max n=1 n=4',h,root(lambda x:fp(x,h)),fp(2*y(pi,1),h),fp(2*y(pi,4),h))
