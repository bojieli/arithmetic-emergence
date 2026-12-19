"""Microscopic release control and exact neutral indistinguishability."""
from acquire import emit,truth
from returns import calibration
import json
from pathlib import Path
def leakage(case):
 m,s,q=case
 N,strong,weak=emit(*case,98721)
 # Form the stride component containing site 0 without coordinates.
 parent=[-1]*N
 def find(u):
  while parent[u]>=0:
   v=parent[u]
   if parent[v]>=0:parent[u]=parent[v]
   u=v
  return u
 for i,j in strong:
  a,b=find(i),find(j)
  if a==b:continue
  if parent[a]>parent[b]:a,b=b,a
  parent[a]+=parent[b]
  parent[b]=a
 labels=[find(i) for i in range(N)]
 z=labels[0]
 hit=[0]*N
 for i,j in weak:
  hit[i]+=int(labels[j]==z)
  hit[j]+=int(labels[i]==z)
 summed={}
 for i,u in enumerate(hit):
  if u:summed[labels[i]]=summed.get(labels[i],0)+u
 size=-parent[z]
 all2=sum(u*u for u in hit)/size
 reduced2=sum(v*v/-parent[i] for i,v in summed.items())/size
 b=truth(m,s,q)['b']
 assert abs(all2-6)<1e-12 and abs(reduced2-2-4/b)<1e-12
 return dict(case=case,b=b,all=all2,projected=reduced2,wave_diff_1=float(calibration(0)[1]**2)*(all2-reduced2))
def neutral(q):
 # Same random permutation under each twist. At current time launch the entire
 # counter orbit of the visible origin uniformly, previous zero.
 import random
 from array import array
 n,a,b=emit(5,5,q,34567)
 links=list(a)+list(b)
 perm=list(range(n));random.Random(34567).shuffle(perm)
 u=[0.]*n
 for i in perm[:5]:u[i]=1.
 old=[0.]*n
 series=[]
 eta=1.003521721648241
 for t in range(41):
  series.append(u[perm[0]])
  if t==40:break
  ft=[1+eta,1+1/eta,1+1/eta,1+eta][t%4]
  f=[ft*x-y for x,y in zip(u,old)]
  for k,(i,j) in enumerate(links):
   w=.04*(1 if k<n*3 else .20890894205034952)
   r=w*(u[i]-u[j])
   f[i]-=r;f[j]+=r
  old,u=u,f
 return series
if __name__=='__main__':
 rows=[leakage(t) for t in [(3,3,1),(9,3,1),(9,3,3),(5,5,1),(25,5,1),(25,5,6)]]
 print(rows)
 a,b=neutral(0),neutral(1)
 print('neutral',max(abs(x-y) for x,y in zip(a,b)))
 assert a==b
 Path('controls.json').write_text(json.dumps(dict(leakage=rows,neutral0=a,neutral1=b),indent=1)+'\n')
