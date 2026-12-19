from itertools import product,permutations
from math import prod,isqrt
from pathlib import Path
import json
def unit(p):
 return next(g for g in range(2,p)if len({pow(g,j,p)for j in range(p-1)})==p-1)
def form(p,n):
 g=unit(p)
 return [pow(g,j%((p-1)//2),p)for j in range(n)]
def construction(p,copies):
 g=unit(p);m=(p-1)//2;n=m*copies
 weights=form(p,n)
 M=list(range(2*n));S=[1]*(2*n)
 for j in range(n):
  k=(j+1)%m+(j//m)*m
  M[2*j]=2*k;M[2*j+1]=2*k+1
  if j%m==m-1:S[2*j+1]=-1
 assert sorted(M)==list(range(2*n))
 assert all((weights[M[2*j]//2]*S[2*j+1]-g*weights[j])%p==0 for j in range(n))
 assert prod(S)==(-1)**copies
 assert pow(g,n,p)==prod(S)%p
 return [p,g,2*n,prod(S)]
def brute(p,n):
 g=unit(p);w=form(p,n)
 reps=[0,0]
 for a in permutations(range(2*n)):
  # Nonzero positions must be mapped bijectively to nonzero positions.
  if any(a[i]//2!=a[i+1]//2 for i in range(0,2*n,2)):continue
  det=(-1)**sum(a[i]>a[j]for i in range(2*n)for j in range(i+1,2*n))
  for signs in product([-1,1],repeat=2*n):
   if all((signs[i]*signs[i+1]*(-1)**(a[i]%2)*w[a[i]//2]-g*w[i//2])%p==0 for i in range(0,2*n,2)):
    h=det*prod(signs)
    assert h%p==pow(g,n,p)
    reps[int(h==1)]+=1
 assert (sum(reps)>0)==(2*n%(p-1)==0)
 assert (reps[1]>0)==(n%(p-1)==0)
 return [p,2*n,*reps]
primes=[p for p in range(3,100,2)if all(p%i for i in range(2,isqrt(p)+1))]
construct=[construction(p,k)for p in primes for k in (1,2,3)]
tests=[brute(p,n)for p in (3,5,7,11)for n in (1,2,3)]
rows=[r.split()for r in Path('../../round160/geometry/classes.txt').read_text().splitlines()[1:]if r.strip()]
ax3=[r for r in rows if r[0]=='3'and r[3]=='1']
ax5=[r for r in rows if r[0]=='5']
assert len(ax3)==1 and ax3[0][4]=='0' and sum(r[4]=='1'for r in ax5)==4
print('constructed',len(construct),'prime count',len(primes))
for r in tests:print(*r)
json.dump([construct,tests],open('results.json','w'))
