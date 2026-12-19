from fractions import Fraction as F
from itertools import combinations,product
from math import prod,gcd,lcm,comb
import json
def primitive(t):
 z=[F(1,prod(j-k for k in t if k!=j))for j in t]
 D=lcm(*(x.denominator for x in z))
 c=[int(x*D)for x in z]
 g=gcd(*c)*(1 if c[0]>0 else -1)
 return tuple(x//g for x in c)
rows=[]
for end in range(3,21):
 for i,j in combinations(range(1,end),2):
  t=(0,i,j,end);w=primitive(t)
  assert all(sum(x*y**p for x,y in zip(w,t))==0 for p in range(3))
  for signs in product([1,-1],repeat=3):
   s=(1,)+signs
   k=sum(x*y for x,y in zip(w,s))
   if k%5:
    rows.append([sum(map(abs,w)),sum(x*x for x in w),end,t,s,w,k])
print('all admissible designs',len(rows),'minimax',min(rows))
for end in [3,4,6,20]:
 best=min(row for row in rows if row[2]<=end)
 print(end,best[:3],sum(1 for row in rows if row[2]<=end and row[0]==best[0]))
w=(1,-2,2,-1);s=(1,-1,-1,-1);t=(0,1,3,4)
assert primitive(t)==w
counts={}
for n in range(2,101):
 for name,base,gain in [('adjacent',n,16),('gap',n,4),('lift',2*n,-2)]:
  classes={gain*q%base for q in range(n)}
  assert len(classes)==(n if name=='lift' else n//gcd(n,gain))
  counts.setdefault(name,[]).append(len(classes))
# Rational aliases and recovery, including independent polynomial coefficients.
checks=0
for n in range(2,26):
 for a,b in product(range(n),repeat=2):
  for mode,m,sign in [('gap',n,s),('lift',2*n,(0,0,0,1))]:
   y=[(F(7,13)+F(23,31)*j-F(11,17)*j*j+F(2*c*a*b,m))%1 for j,c in zip(t,sign)]
   total=sum(x*v for x,v in zip(w,y))%1
   assert total==F((4 if mode=='gap'else -1)*a*b,n)%1
   if mode=='lift':assert int((-total%1)*n)==a*b%n
   checks+=1
print('rational combinations',checks)
# An exact ambiguity at the error threshold. The two classes are 1/n apart.
for weights,slots in [((1,-3,3,-1),(0,1,2,3)),(w,t)]:
 for n in [3,5,7,9,11]:
  eps=F(1,2*n*sum(map(abs,weights)))
  e=[eps if z>0 else -eps for z in weights]
  assert sum(x*y for x,y in zip(weights,e))==F(1,2*n)
  # Slots with this doubled error difference equal a product plus a quadratic.
  q=pow(2*sum(x*y for x,y in zip(weights,(1,-1,1,-1) if slots[-1]==3 else s)),-1,n)
  z=[2*u-F(2*q*c,n) for u,c in zip(e,(1,-1,1,-1)if slots[-1]==3 else s)]
  z[0]-=sum(x*y for x,y in zip(weights,z))
  assert sum(x*y for x,y in zip(weights,z))==0
  value=sum(z[i]*prod(F(slots[3]-slots[j],slots[i]-slots[j])for j in range(3)if i!=j)for i in range(3))
  assert value==z[3]
json.dump(dict(classes=counts,best=min(rows),checks=checks),open('exact.json','w'))
