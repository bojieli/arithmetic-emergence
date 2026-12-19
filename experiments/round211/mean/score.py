from pathlib import Path
from itertools import combinations
p=[list(map(float,l.split()[1:]))for l in Path('predictions.txt').read_text().splitlines()]
R={}
for l in Path('raw.txt').read_text().splitlines():
 g,d,i,n,x,y=map(float,l.split())
 R[g,d,i,n]=(x,y)
I=range(25)
def dist(a,b):return max(abs(x-y)for x,y in zip(a,b))
for g in [0,.032]:
 for j in range(2):
  for length in (1,16):
   for chans in [(0,),(1,),(0,1)]:
    v=[[R[g,d,i,n][j] for d in chans for n in range(1,length+1)]for i in I]
    pairs=[dist(v[i],v[l])for i,l in combinations(I,2)]
    print(g,j,length,chans,len({tuple(q for q in I if dist(x,v[q])<1e-13)for x in v}),min((q for q in pairs if q>=1e-13),default=0))
print('error',max(abs(R[.032,d,i,1][j]-p[i][d*2+j])for i in I for d in range(2)for j in range(2)))
print('correct',sum(i==min(I,key=lambda q:dist([R[.032,d,i,1][0] for d in range(2)],p[q][::2]))for i in I))
