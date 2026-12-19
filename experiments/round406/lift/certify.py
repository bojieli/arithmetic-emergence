from fractions import Fraction as F
from math import factorial
def atan(x):
 return sum((-1)**i*F(1,(2*i+1)*x**(2*i+1)) for i in range(30))
pi=16*atan(5)-4*atan(239)
assert 20*F(1,61*5**61)<F(1,10**40)
assert pi<F(22,7) and F(22,7)**62/factorial(62)<F(1,10**50)
def cosine(i,n):
 a=2*pi*min(i,n-i)/n
 return sum((-1)**j*a**(2*j)/factorial(2*j) for j in range(31))
def run(n,g):
 r=n//2
 D=10**15
 # measure 8(M−(g k/r)^2) in units 1/D, bound diagonal coefficient by ±2
 c=[cosine(i,n) for i in range(n)]
 ds=[[int(D*(4-2*c[(j+k*f)%n]-8*(g*k/r)**2)) for k in range(r,0,-1) for j in range(n)] for f in range(n)]
 def path(values):
  p,q=0,1
  for a in values:p,q=q,q*a-D*D*p
  return q
 def cycle(f,a,side):
  d=[ds[b][a]+side for b in f]
  return path(d)-D*D*path(d[1:-1])-2*D**n
 def passed(f):
  for a in range(r*n):
   d=[ds[b][a]-2 for b in f]
   assert all(path(d[:l])>0 for l in range(1,n))
   assert cycle(f,a,-2)>0
 good=[list(range(n)),[(-i)%n for i in range(n)]]
 for f in good:passed(f)
 found=[];cuts=[0]*(n+1);visits=0
 def go(f,p,q):
  nonlocal visits
  visits+=1
  for i,d in enumerate(ds):
   t=[]
   for v,y,z in zip(d,p,q):
    a=(v+2)*z-D*D*y
    if a<0:break
    t.append(a)
   if len(t)<r*n:cuts[len(f)+1]+=n**(n-len(f)-1);continue
   if len(f)+1<n:go(f+[i],q,t);continue
   if any(cycle(f+[i],a,2)<0 for a in range(n*r)):cuts[n]+=1;continue
   found.append(f+[i])
 go([0],[1]*(n*r),[z+2 for z in ds[0]])
 assert found==good and sum(cuts)+2==n**(n-1)
 print(n,float(g),visits,sum(cuts),found,flush=True)
for n,g in [(3,'0.398'),(5,'0.415'),(7,'0.416'),(9,'0.4137'),(11,'0.41013')]:run(n,F(g))
