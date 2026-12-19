"""Exact determinant certificate for the h^2 coefficients, using rational K as written."""
from fractions import Fraction as F
from functools import cache
import json
from formula import O,shift,r
K=F('0.20890894205034952');k=K/64;J=1+K-k;C=12*(1+K)
def check(L):
 @cache
 def nbr(i):
  return [(shift(i,a,t,L),k if abs(t)==1 else J)for a in range(3)for t in (1,-1,5,-5)]
 def lap(f,i):return sum(w*(f(i)-f(j)) for j,w in nbr(i))
 def delta(i):return int(i==O)
 def coeff(x):
  @cache
  def X(i):return delta(i)-x*lap(delta,i)/50
  @cache
  def V(i):return X(i)-lap(X,i)/C
  @cache
  def terms(i):
   a=b=c=0
   for axis in range(3):
    for step in [1,-1,4,-4]:
     j=shift(i,axis,step,L);w=k*(4 if abs(step)==1 else 1)/5
     dx=X(i)-X(j);dv=V(i)-V(j);v=V(i)+V(j)
     a+=w*dx*dx/2;b+=w*v*dx;c+=w*dv*(v+dv/2)
   return a,b,c
  def A(i):
   a,b,c=terms(i)
   return a+b-lap(lambda j:terms(j)[0],i)/C
  def B(i):return terms(i)[2]-lap(lambda j:terms(j)[2],i)/C
  return A,B
 a,b=coeff(0)
 assert a(O)>0 and b(O)>0
 def det(x):
  u,v=coeff(x)
  return (a(O)*v(O)-b(O)*u(O)-F(1,50)*x*x*(a(O)*lap(b,O)-b(O)*lap(a,O)))/1250
 assert det(0)==0
 slope=(det(1)-det(-1))/2;quad=det(1)-slope
 lo=F(125,126);hi=F(1)
 lower=lo*min(slope+quad*lo,slope+quad*hi)
 assert lower>F(2,10**9)
 approx=float(slope)/r+float(quad)/(r*r)
 (x,i,j),(y,m,n)=json.load(open('coeff.json'))[str(L)]
 assert abs(i*n-j*m-approx)<1e-20
 print(L,'linear',float(slope),'quadratic',float(quad),'lower',float(lower),'determinant',approx)
 return [str(x)for x in (a(O),b(O),slope,quad,lower)]
if __name__=='__main__':
 with open('certificate.json','w') as f:json.dump({n:check(n)for n in (12,14,18)},f)
