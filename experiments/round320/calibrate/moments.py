from choose import *
from fractions import Fraction as F
def series(tag):
 f=list(map(int,tag));v=[1]+[0]*124
 I=lambda x,y,z:25*(x%5)+5*(y%5)+z%5
 adj=[(I(x+1,y,z),I(x-1,y,z),I(x,y+1,z+f[x]),I(x,y-1,z-f[x])) for x,y,z in itertools.product(range(5),repeat=3)]
 M=[]
 for k in range(32):
  assert v[1]==v[4] and v[2]==v[3]
  M.append([v[0],v[1],v[2],sum(v[:5])])
  v=[4*x-v[a]-v[b]-v[c]-v[d] for x,(a,b,c,d) in zip(v,adj)]
 return list(zip(*M))
def conv(a,b,k):
 return sum(math.comb(k,j)*a[j]*b[k-j] for j in range(k+1))
def exact(tag):
 h,u,v,n=series(tag)
 assert n==N
 basis=[]
 for k in range(32):
  row=[F(conv(A,u,k)),F(conv(A,v,k)),F(conv(N,h,k)-conv(A,h,k))]
  for p,b in basis:
   row=[y-row[p]*x for y,x in zip(row,b)]
  if any(row):
   p=next(i for i,x in enumerate(row) if x)
   if p==2:return {'conflict':k,'rank':len(basis)}
   basis.append((p,[x/row[p] for x in row]))
 assert tag==r['ref'] and len(basis)==2
 assert all(2*(a+b)==c for _,(a,b,c) in basis)
 return {'conflict':None,'rank':2}
A,_,_,N=series(r['ref'])
out={tag:exact(tag) for tag in tags}
from collections import Counter
print(Counter((row['conflict'],row['rank']) for row in out.values()))
Path('exact.json').write_text(json.dumps(out,indent=1))
