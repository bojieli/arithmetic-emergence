from test import *
from empty import project
from random import Random
import json
rng=Random(87236)
def action(info,d,g,A,B):
 (x,U),(y,V)=A,B
 l=dot(d,d)
 z=plus(V,U,-1)
 total=inner(z,rev(z)).real-l*inner(U,rev(U)).real
 for I,p,q in zip(info,x,y):
  F=force(I[3],(p[0],q[0]),(p[1],q[1]))
  total+=2*g*inner(U,rev(F)).real+I[1]*sum(abs(a-b)**2-(2-I[2])*abs(a)**2 for a,b in zip(p,q))
 return total
def rand(m):return tuple(rng.uniform(-1,1)+1j*rng.uniform(-1,1)for i in range(m))
def shift(s,u):
 x,v=s
 return ([plus(x[0],u[:2]),plus(x[1],u[2:4])],plus(v,u[4:]))
def trial(info,d,g,channel):
 if channel:info=project(info,d,False)
 a,b,h,H=launch(info,d,.77,g)
 start=([rand(2),rand(2)],rand(10))
 mid=([rand(2),rand(2)],rand(10))
 x,U=start;y,V=mid
 k=[coeff(t[3],vector(rev(V),g))for t in info]
 c=[coeff(t[3],vector(rev(U),g))for t in info]
 z=[step(*r)for r in zip(info,x,y,c,k)]
 S=plus(*(force(t[3],(x[0],q[0]),(x[1],q[1]))for t,x,q in zip(info,y,z)))
 W=tuple((2-dot(d,d))*m-n+g*t for m,n,t in zip(V,U,S))
 def deriv(r):
  def val(z):
   j=shift(mid,vector(r,z))
   return action(info,d,g,start,j)+action(info,d,g,j,(x1,W))
  return (8*(val(.125)-val(-.125))-(val(.25)-val(-.25)))/1.5
 x1=z
 first=abs(deriv(rand(14)))
 x1=[plus(z[0],(.01,-.02j)),z[1]]
 second=abs(deriv(rand(14)))
 return first,second
z=[trial(info,d,.035,tt)for r in (-1,2)for info,d in taps(r,1)for tt in (True,False)]
print('action',max(x for x,y in z),min(y for x,y in z))
assert max(x for x,y in z)<1e-10 and min(y for x,y in z)>1e-7
Path('variation.json').write_text(json.dumps(z))
