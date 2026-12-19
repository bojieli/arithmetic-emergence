from first import *
from certify import b as K2
from itertools import combinations_with_replacement
# isolate 25th roots via Chebyshev cosine equation
def f25(x):
 return 16*x**5-20*x**3*S**2+5*x*S**4
def cos25(j):
 k=min(j,25-j)
 if k%5==0:return rnd(C[k//5])
 # one specified interval of width 2/S, certified by opposite signs.
 r=round(S*np.cos(2*np.pi*k/25))
 y=C[k%5]
 l,h=sorted([f25(r-1),f25(r+1)])
 assert l*D < y.l*S**5 <= y.h*S**5 < h*D
 return r
U=np.array([cos25(j) for j in range(25)])
assert min(-np.diff(U[:13]))>10
# order-five character test
for i in range(6):
 for j in range(6-i):
  vals=[(5-i-j)*S+i*U[a]+j*U[b] for a,b in [(5,10),(10,5)]]
  if all(min(abs(5*x-y) for x in H)<1000020 for y in vals):
   assert i==5 or j==5 or i+j==0
# cyclic quotient => power 5 subgroup phases synchronized; only fifth roots of fixed primitive fifth root possible
margin=min(max(min(abs(5*x-sum(U[(j+5*k+5*h)%25] for k in line)) for x in H) for h in range(5)) for line in combinations_with_replacement(range(5),5) for j in range(1,5))
assert margin>5*200010
print('one-dimensional rank-10 exclusion: order-25 grid gap at least',(margin-10)/(5*S))
hist=Counter(rnd(b+2*c) for b in K2 for c in C)
A=np.array(list(hist))
assert len(A)==48 and sum(hist[i] for i in A if i>14*S)==3
def dist(y):
 j=np.searchsorted(np.sort(A),y)
 a=np.sort(A)
 return np.minimum(abs(a[np.clip(j,0,len(a)-1)]-y),abs(a[np.maximum(0,j-1)]-y))
cases=[]
for a in range(9):
 for b in range(9-a):
  vals=[(16-2*(a+b))*S+2*a*U[i]+2*b*U[j] for i,j in [(5,10),(10,5)]]
  if dist(vals).max()<1000020:cases.append((a,b))
assert set(sum(t) for t in cases)=={0,1,5,6}
print('second-band H restriction cases',cases)
# nearest-neighbor completion of three remaining samples by recurrence
# target entries not exceeding limit in case 5
def residual(m,small=False):
 a=A[A<14*S] if small else A
 u,v=np.meshgrid(a-m,a-m)
 c=2*U[5]
 # division by S by floor causes <1 scaled unit
 t=np.stack([c*v//S-u,-c*(v+u)//S,c*u//S-v])+m
 if small:
  return min(np.min(np.max(np.minimum.reduce([abs(t-b) for b in a]),axis=0)),10**12)
 return np.min(np.max(dist(t),axis=0))
gap5=residual(6*S,True)
assert gap5>2620500
print('total5 recurrence residual',gap5/S)
for k in [1,2]:
 c=2*U[k::5]
 gap1=dist(A[:,None]-c[0]+c).max(1).min()
 assert gap1>2000100
 means=[(4-2*(a+b))*S+2*a*U[5]+2*b*U[10] for a in range(3) for b in range(3-a)]
 gap6=min(max(residual(m+h) for h in c) for m in means)
 assert gap6>2620500
 print('phase class, total1 differences and total6 recurrence residual',k,gap1/S,gap6/S)
