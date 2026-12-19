import emit
from emit import *
from math import atan
def vectors(n):
 x=2*atan(1/(25*n))*n*L.c/.2
 return [mul(j,x)for j in [(1,2,4),(4,3,1),(2,4,1),(3,1,4)]]
def moving(n,ds,t):
 p,k,q,u=vectors(n);d=ds[2]
 P=plus(p,k);a=norm(plus(q,u,-1))
 wave=lambda z:shell(n,0,z,1)
 p,k=wave(p),wave(k);R=wave(mul(d,t))
 def inout(z):
  b=plus(q,a,z)
  return wave(b),wave(plus(plus(P,b,-1),R[1:],-1))
 def residual(z):
  A,B=inout(z)
  return p[0]+k[0]-A[0]-B[0]-R[0]
 lo=-.1;hi=.1
 assert residual(lo)<0<residual(hi)
 for _ in range(55):
  z=(lo+hi)/2
  if residual(z)<0:lo=z
  else:hi=z
 return p,k,*inout(z),R,abs(residual(z))
def test(n,ds,t):
 p,k,q,u,R,err=moving(n,ds,t)
 S,H,w=source(n,p,q);K,B,v=source(n,k,u)
 A,O,D,J,a=legs(n,p,q,K,B);F,P,U,M,b=legs(n,k,u,S,H)
 G=avg(n,R,E.gravity(near(n,S),avg(n,S,H),near(n,K),avg(n,K,B),near(n,R)))
 full=add(add(add(A,F),add(J,M)),G)
 d=skew(n,R)
 return div(d,full),length(div(d,full))/(length(d)*size(full)),err
def predict(n):
 p,k,q,u=[shell(n,0,v,1)for v in vectors(n)]
 S,H,w=source(n,p,q);K,B,v=source(n,k,u)
 elastic=contract(B,V(n,p,q))
 c=sqrt(law.metric(n,(0.,)*3)[1][0])/L.c
 def gradient(x):
  def slope(i,z):
   a=tuple(z*(i==j)for j in I)
   return (den(n,plus(x,a))-den(n,plus(x,a,-1)))/(2*z*(c if i else 1))
  return tuple((4*slope(i,.0005)-slope(i,.001))/3 for i in I)
 g=[gradient(x)for x in (p,k,q,u)]
 defect=plus(plus(g[2],g[3]),plus(g[0],g[1]),-1)
 return elastic,mul(defect,elastic/4)
if __name__=='__main__':
 for n in (4,8,16,32,64):
  elastic,expected=predict(n)
  for j,d in enumerate([(1,2,3),(1,-3,2),(-2,3,1)]):
   for t in (.01,.001,.0001,1e-5,1e-6,1e-7):
    y,w,e=test(n,(None,None,norm(d)),t)
    print(n,j,t,elastic,length(expected),length(y),length(plus(y,expected,-1))/length(expected),w,e)
