from score import a,dist
from math import sqrt
from statistics import median
def unit(d):
 l=sqrt(sum(x*x for x in d))
 return [x/l for x in d]
axes=list(map(unit,[(1,2,3),(1,-3,2),(-2,3,1),(4,1,2),(2,4,-1),(-1,1,4)]))
def solve(A):
 for i in range(4):
  p=max(range(i,4),key=lambda k:abs(A[k][i]))
  A[i],A[p]=A[p],A[i]
  z=A[i][i];A[i]=[v/z for v in A[i]]
  for j in range(4):
   if i!=j:A[j]=[v-A[j][i]*u for u,v in zip(A[i],A[j])]
 return [r[4:] for r in A]
def check(m,n,t,s):
 def fit(i,z):
  def v(t,j):return a[m,n,i,z,t][j]
  return [(8*v(t/4,j)-6*v(t/2,j)+v(t,j))/3 for j in range(s,s+4)]
 def k(i,z):return [-1.]+[z*x for x in axes[i]]
 M=solve([k(i,z)+fit(i,z) for i,z in [(0,1),(0,-1),(1,1),(2,1)]])
 sym=max(abs(M[i][j]-M[j][i])for i in range(4)for j in range(4))
 def predict(x):return [sum(v*w for v,w in zip(x,col))for col in zip(*M)]
 err=max(dist(fit(i,z),predict(k(i,z)))for i in (3,4,5)for z in (-1,1))
 return max(abs(x)for row in M for x in row),sym,err
for m in (0,1):
 for n in (4,8,16,32,64):
  for t in (.001,.0005):
   x=check(m,n,t,2);y=check(m,n,t,6)
   assert x[1]>1e-4 and max(x[2],y[1],y[2])<2e-8
   print(m,n,t,*x,*y)
