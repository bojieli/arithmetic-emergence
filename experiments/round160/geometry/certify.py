"""Exact finite-block spectral brackets via Newton identities over Z[ζ+ζ^-1]."""
from check import alg,it,matrix
from math import comb
def mul(x,y):
 a,b=x;c,d=y
 return a*c+b*d,a*d+b*c-b*d
def positive(x):
 a,b=x;u=2*a-b
 if b==0:return u>0
 if b>0:return u>=0 or u*u<5*b*b
 return u>0 and u*u>5*b*b
def polynomials(B,k):
 A,D,f=alg.split(B);m=len(A[0]);pts=list(it.product(range(5),repeat=m));n=len(pts)
 for shift in range(5):
  links=[]
  for x in pts:
   row=[]
   for j,(a,b) in enumerate(zip(A,D)):
    for sign in (1,-1):
     y=tuple((t+sign*s)%5 for t,s in zip(x,a))
     h=(sign*(k*sum(z*(t+3*sign*s)for z,t,s in zip(b,x,a))+shift*(j==f[0])))%5
     row.append((pts.index(y),h))
   links.append(row)
  # A is adjacency. Expand det(tI-A) in descending powers of t.
  counts=[[[int(i==j and s==0)for s in range(5)]for j in range(n)]for i in range(n)]
  traces=[];co=[(1,0)]
  for r in range(1,n+1):
   nxt=[[[0]*5 for j in range(n)] for i in range(n)]
   for i,row in enumerate(links):
    for j,h in row:
     for v,w in zip(nxt[i],counts[j]):
      for s in range(5):v[(s+h)%5]+=w[s]
   counts=nxt
   c=[sum(counts[i][i][s] for i in range(n)) for s in range(5)]
   assert c[1]==c[4] and c[2]==c[3]
   traces.append((c[0]-c[2],c[1]-c[2]))
   a,b=map(sum,zip(*(mul(x,y) for x,y in zip(co,reversed(traces)))))
   assert a%r==b%r==0
   co.append((-a//r,-b//r))
  yield co
  if not any(B[f[0]]):break # Other shifts add positive scalar to Laplacian.
def above(co,d,p,q):
 # All roots of det((2d - p/q + x)I - A) strictly negative iff all coefficients positive.
 n=len(co)-1
 for i in range(n+1):
  a=b=0
  for j,(u,v)in enumerate(co[:n-i+1]):
   fac=q**j*comb(n-j,i)*(2*d*q-p)**(n-j-i)
   a+=fac*u;b+=fac*v
  if not positive((a,b)):return False
 return True
with open('classes.txt') as inp,open('brackets.txt','w') as out:
 next(inp);q=10**7
 print('d B chi1_lo chi1_hi chi2_lo chi2_hi units_1e-7',file=out)
 for line in inp:
  a=line.split();d=int(a[0]);B=matrix(d,list(map(int,a[1])))
  bounds=[]
  for k in [1,2]:
   t=round(q*float(a[7+k]));ps=list(polynomials(B,k))
   assert all(above(P,d,t-1,q)for P in ps)
   assert not all(above(P,d,t+1,q)for P in ps)
   bounds.extend([t-1,t+1])
  assert a[4]=='1' or bounds[1]<bounds[2] or bounds[3]<bounds[0]
  print(d,a[1],*bounds,file=out)
