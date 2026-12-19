import random,itertools,json
from decimal import Decimal as D,getcontext
from pathlib import Path
getcontext().prec=70
def exponents(n):
 return [a for a in itertools.product(range(5),repeat=n) if 1<=sum(a)<=4]
def values(q,terms):
 powers=[[D(1),x,x*x,x*x*x,x*x*x*x] for x in q]
 out=[]
 for term in terms:
  a=D(1)
  for i,k in enumerate(term):a*=powers[i][k]
  out.append(a)
 return out
def rank(a,tol):
 M=[v.copy() for v in a];m=len(M);n=len(M[0])
 j=0;piv=[]
 for col in range(n):
  k=max(range(j,m),key=lambda x:abs(M[x][col]))
  if abs(M[k][col])<=tol:continue
  M[j],M[k]=M[k],M[j];piv.append(abs(M[j][col]))
  for r in range(j+1,m):
   u=M[r][col]/M[j][col]
   for t in range(col+1,n):M[r][t]-=u*M[j][t]
  j+=1
 return j,float(min(piv))
def sample(n,nonlinear):
 rng=random.Random(7562+n)
 terms=exponents(2*n);rows=[];peak=D(0)
 b=D('.24')*(1+D('.20890894205034952'))
 def apply(v,i):return D('1.96')*v[i]+b*(v[n-1-i]-v[i])
 def energy(x,y):return sum(x[i]*x[i]+y[i]*y[i]-x[i]*apply(y,i) for i in range(n))
 for j in range(2*len(terms)+1):
  q=[D(rng.randint(10,350))/100 for i in range(n)]
  p=[D(rng.randint(-350,350))/100 for i in range(n)]
  z=[apply(q,i)-p[i]+(D('.008')*q[i]*q[i].ln() if nonlinear else 0) for i in range(n)]
  peak=max(peak,abs(energy(z,q)-energy(q,p)))
  rows.append([a-b0 for a,b0 in zip(values(z+q,terms),values(q+p,terms))])
 a=rank(rows,D('1e-28'));b0=rank(rows,D('1e-45'))
 assert a[0]==b0[0] and (a[0]==len(terms))==nonlinear
 if not nonlinear:assert peak<D('1e-60')
 return dict(components=n,logarithm=nonlinear,size=[len(rows),len(terms)],rank=a[0],min_pivot=a[1],quadratic_error=float(peak))
if __name__=='__main__':
 a=[sample(n,b) for n in [1,2] for b in [False,True]]
 Path('polynomial.json').write_text(json.dumps(a,indent=2)+'\n')
 print(a)
