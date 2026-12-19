from bound import *
# Q(sqrt5), exact sign via squaring
from itertools import permutations
def mul(p,q):return (p[0]*q[0]+5*p[1]*q[1],p[0]*q[1]+p[1]*q[0])
def sign(a,b):
 if a*b<0:return (1 if a>0 else -1)*(1 if a*a>5*b*b else -1)
 return int(a+b>0)-int(a+b<0)
def det(r,z):
 a=b=F(0)
 for perm in permutations(range(5)):
  t=((-1)**sum(i>j for n,i in enumerate(perm) for j in perm[n+1:]),0)
  for i,j in enumerate(perm):
   if i==j:
    k=(i*r)%5
    t=mul(t,(F(2)-8*z,0) if k==0 else (F(9,2)-8*z,F(-1 if k in (1,4) else 1,2)))
   elif (i-j)%5 in (1,4):t=mul(t,(-1,0))
   else: t=(0,0);break
  a+=t[0];b+=t[1]
 return sign(a,b)
B={}
for r in [1,2]:
 B[r]=[]
 for x in bands(r)**2:
  c=F(round(x*10**10),10**10);l=c-F(1,10**10);h=c+F(1,10**10)
  assert det(r,l)*det(r,h)==-1 and (not B[r] or l>B[r][-1][1])
  B[r].append((l,h))
 print('charged',r,B[r])
B[4]=B[1]
l=F(22360679774,10**10);h=l+F(1,10**10)
assert l*l<5<h*h
B[0]=[(F(0),F(0)),((5-h)/16,(5-l)/16),((5+l)/16,(5+h)/16)]
assert B[2][0][1]<4*B[1][0][0] and B[2][0][0]>B[1][0][1]
for r,a,n in [(1,0,89),(1,2,69),(2,0,172),(2,4,52)]:
 l,h=B[r][0];k=F(n,1000)
 for u,v in B[a]:
  assert 4*l>v+8*k*k or u>4*h+8*k*k
 print('verified',r,a,k)
