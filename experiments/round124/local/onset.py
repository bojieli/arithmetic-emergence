from tangent import *
from rotating import free,g
from decimal import Decimal as Z,getcontext
getcontext().prec=40
def det(M):
 m=[[Z(i==j)-Z(x) for j,x in enumerate(v)] for i,v in enumerate(M)]
 t=Z(1)
 for i in range(30):
  j=max(range(i,30),key=lambda j:abs(m[j][i]))
  if j!=i:m[i],m[j]=m[j],m[i];t=-t
  t*=m[i][i]
  for j in range(i+1,30):
   w=m[j][i]/m[i][i]
   for k in range(i+1,30):m[j][k]-=m[i][k]*w
 return float(t)
s=Path('tangent.py').read_text()
exec(s[s.index('def scan('):s.index(' es=eigen(v)')].replace('def scan','def product')+' return v\n')
B2=2*gam**2*lam**2*sum(g[n]*sum(abs(u)**2 for u in y) for n,y in enumerate(free))**2/(5*sum(r*r for r in g)*sum(abs(u)**2 for y in free for u in y))
d0=D*tau*tau
with open('onset.txt','w') as out:
 print('p N B2 asymptotic_scale predicted_d observed_d ratio determinant_half determinant_double',file=out)
 for p in [3,5]:
  for N in (10,20,40,80,160):
   row,X=make(p,N,15,1)
   A=row[4];mu=row[-2]
   estimate=2*B2*A*A/(sqrt(mu*mu+4*B2*A*A)+mu)
   def test(d):return det(product(X,A,p,1,d))
   l,h=estimate/2,estimate*2
   x,y=test(l),test(h)
   assert x<0<y,(x,y)
   for _ in range(17):
    mid=(l+h)/2
    if test(mid)<0:l=mid
    else:h=mid
   edge=.5*(l+h)
   print(p,N,B2,d0*(d0+(mu*N*N if p==3 else 0))/(B2*225),estimate,edge,edge/estimate,x,y,file=out,flush=True)
