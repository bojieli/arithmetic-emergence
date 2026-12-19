"""Supplementary identity for projection via signed rectangular walks on R52."""
from pathlib import Path
import math,cmath,json
M=150
def step(site,d):
 x,y,z=site
 if abs(d)==1:return (x+d)%M,y,z
 return x,(y+d//2)%M,(z+(d//2)*x)%5
def walk(k,site):
 if k==0:return site
 dx=(1 if k>0 else -1)
 for move in [dx]*abs(k)+[2]+[-dx]*abs(k)+[-2]:site=step(site,move)
 return site
count=0;maxmean=0;maxamp=0
for x in range(M):
 for y in range(M):
  for z in range(5):
   ends=[walk(k,(x,y,z)) for k in (0,1,-1,2,-2)]
   assert sorted(ends)==[(x,y,i) for i in range(5)]
   assert [e[-1] for e in ends]==[(z+k)%5 for k in (0,1,-1,2,-2)]
   count+=1
chars=[sum(cmath.exp(1j*math.tau*j*k/5) for k in (0,1,-1,2,-2))/5 for j in range(5)]
assert max(abs(v-int(j==0)) for j,v in enumerate(chars))<1e-14
# A polynomial in the undirected graph Laplacian on the whole finite graph
# cannot give P if neutral and nonneutral eigenspaces share an eigenvalue.
# No such spectral claim is needed for the walk identity above.
for j in range(1000):
 v=[math.sin((j+1)*k*1.631)+math.cos(j*.123+3*k) for k in range(5)]
 a=sum(v)/5;h=j/999;u=[(1-h)*x+h*a for x in v];b=sum(u)/5
 maxmean=max(maxmean,abs(b-a))
 maxamp=max(maxamp,abs(sum((x-b)**2 for x in u)-(1-h)**2*sum((x-a)**2 for x in v)))
assert maxmean<1e-14 and maxamp<1e-13
report=dict(walks_checked=count*5,sites=count,character_eigenvalues=[[x.real,x.imag] for x in chars],mean=maxmean,power=maxamp)
Path('algebra.json').write_text(json.dumps(report,indent=1)+'\n');print(report)
