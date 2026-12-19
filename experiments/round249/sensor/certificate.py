"""Integer arithmetic certificate. Homogenize each row to cubic by multiplying by 5*C^2 and denominator(x)^3."""
def rows(n):
 k=17+25*n;d=6400*(1+n)
 J=d+63*k;C=12*(d+64*k)
 dims=(24,12,20)
 def neigh(i):
  for ax,r in enumerate(dims):
   for h in [1,4,5]:
    for sign in [-1,1]:
     p=list(i);p[ax]=(p[ax]+sign*h)%r
     yield tuple(p),h
 o=(0,0,0);group={o:0}
 for i,h in neigh(o):
  if h!=4:group[i]=h
 A={0:C//2,1:k,5:J,None:0}
 for m in range(1,13):
  for s in [0,1]:
   w={1:k*(4+s),4:k*(1-s),5:5*J*s}
   R={0:0,1:0,5:0}
   for i,l in group.items():
    for j,h in neigh(i):
     R[l]+=w[h]*((m-1)*C*C*((i==o)-(j==o))**2+(A[l]-A[group.get(j)])**2)
   yield (m,s),tuple(R.values())
def det(a,b,c):
 return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3])for i in range(3))
def coeff(v):
 # Newton forward differences. Convert falling factorials to monomials.
 out=[0]*len(v);base=[1]
 while v:
  for i,b in enumerate(base):out[i]+=v[0]*b
  j=len(base)
  v=[b-a for a,b in zip(v,v[1:])]
  assert all(x%j==0 for x in v)
  v=[x//j for x in v]
  base=[a-(j-1)*b for a,b in zip([0]+base,base+[0])]
 return out
r=[dict(rows(z))for z in range(10)]
count=0
from itertools import permutations
for m,n in permutations(range(1,13),2):
 vals=[x for s in [0,1]for x in coeff([det(y[m,0],y[m,1],y[n,s])for y in r])]
 if not (max(vals)<0 or min(vals)>0):print('failed',m,n,min(vals),max(vals))
 else:count+=1
print('strict separation',count,'of 132 ordered pairs')
assert count==132
