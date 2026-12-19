"""Check inferred projected-action leakage against a direct sum over crossing bonds."""
import math, cmath, random, json
from itertools import product
def audit():
 rng=random.Random(91462)
 h=.2; K=.20890894205034952; m=10;n=20
 I=list(product(range(m),range(m),range(n)))
 q=[cmath.exp(-2j*math.pi*k/5) for k in range(5)]
 def proj(a):return .4*sum(v*b for v,b in zip(a,q))
 def edges(i):
  x,y,w=i
  for a in range(3):
   for d in [1,-1,5,-5]:
    j=list(i); j[a]=(j[a]+d)%[m,m,n][a]
    yield tuple(j),(x*d if a==1 else 0)%5, (K if abs(d)==1 else 1.)
 def rand():return {i:[(-1)**sum(i)*84.8+rng.uniform(-70,70) for _ in q] for i in I}
 def j(a,b):return (a.conjugate()*b).imag/h
 u,p=rand(),rand()
 Z={i:proj(u[i]) for i in I}
 F={i:[x*(.1*math.log(x*x)-1) for x in u[i]] for i in I}
 J={i:j(Z[i],proj(p[i])) for i in I}
 S={i:-h*(Z[i].conjugate()*proj(F[i])).imag for i in I}
 J1={}
 for i in I:
  a=[2*x-p[i][k]+h*h*(F[i][k]+sum(g*(u[r][(k+s)%5]-x) for r,s,g in edges(i))) for k,x in enumerate(u[i])]
  J1[i]=j(proj(a),Z[i])
 def test(r,R):
  net=math.fsum(J[i]-J1[i]+S[i] for i in r)+math.fsum(J1[i] for i in r-R)-math.fsum(J1[i] for i in R-r)
  flow=h*math.fsum(g*(Z[i].conjugate()*q[s].conjugate()*Z[t]).imag for i in r for t,s,g in edges(i) if t not in r)
  swept=math.fsum(J1[i] for i in r-R)-math.fsum(J1[i] for i in R-r)
  direct=flow+swept
  err=abs(direct-net)/math.fsum(abs(J[i]) for i in r)
  assert err<2e-14
  return dict(net=net,bonds=flow,moving_edge=swept,error_fraction=err)
 def region(c):return {(x,y,w) for x,y,w in I if (x-5)**2+(y-5)**2<=9 and abs(math.remainder(w-c,n))<5}
 a,b=region(19),region(0)
 return dict(all=test(set(I),set(I)),fixed=test(a,a),moving=test(a,b))
if __name__=='__main__':print(json.dumps(audit(),indent=2))
