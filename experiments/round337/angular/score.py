from statistics import median
from math import dist
from itertools import combinations
r=[list(map(float,x.split()))for x in open('angle.txt')]
assert len(r)==600
a={tuple(x[:5]):x[5:]for x in r}
assert len(a)==600
for m in (0,1):
 for n in (4,8,16,32,64):
  def fit(i,t,start):
   def pair(t,j):return sum(a[m,n,i,s,t][j] for s in (-1,1))
   return [(8*pair(t/4,j)-6*pair(t/2,j)+pair(t,j))/3 for j in range(start,start+4)]
  def spread(t,start):
   return max(dist(fit(i,t,start),fit(j,t,start)) for i,j in combinations(range(6),2))
  x=[spread(t,s)for s in (2,6,10)for t in (.001,.0005)]
  print(m,n,a[m,n,0,1,.01][0],median(row[1]for key,row in a.items()if key[:2]==(m,n)and key[4]==.01),*x)
