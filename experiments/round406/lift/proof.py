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
def run(n,g,winner,permutation=False):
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
 # Subtract constants and rotate input columns. Choose the least cyclic
 # difference word, also allowing simultaneous negation.
 passed(winner)
 visits=0;found=[]
 def search(f,word,p,q):
  nonlocal visits
  visits+=1
  for i,d in enumerate(ds):
   if permutation and i in f:continue
   w=word+[(i-f[-1])%n]
   if any(w[:len(w)-l]>[(s*z)%n for z in w[l:]]
          for l in range(len(w)) for s in [1,-1]):continue
   t=[]
   for v,y,z in zip(d,p,q):
    a=(v+2)*z-D*D*y
    if a<0:break
    t.append(a)
   if len(t)<r*n:continue
   if len(f)+1<n:
    search(f+[i],w,q,t)
   elif all(cycle(f+[i],a,2)>=0 for a in range(n*r)):
    found.append(f+[i])
 search([0],[],[1]*(n*r),[z+2 for z in ds[0]])
 def canonical(f):
  return min(tuple((s*(f[(i+d*k)%n]-f[i]))%n for k in range(n))
             for i in range(n) for s in [-1,1] for d in [-1,1])
 assert set(map(canonical,found))=={canonical(winner)}
 assert sorted(winner)==list(range(n)) or not permutation
 print(n,float(g),permutation,visits,len(found),canonical(winner),flush=True)
if __name__=='__main__':
 for n,g in [(3,'0.398'),(5,'0.415'),(7,'0.416'),(9,'0.4137'),(11,'0.41013'),(13,'0.40686250')]:
  run(n,F(g),list(range(n)))
 run(15,F('0.4042'),[0,1,2,14,13,10,11,12,9,8,5,6,7,4,3])
 run(15,F('0.4042'),[0,1,2,14,13,10,11,12,9,8,5,6,7,4,3],True)
