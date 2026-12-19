from math import sqrt
from itertools import product
from pathlib import Path
import json
from run import filters,paths
def radial_sites(minimum):
 result=set()
 for j in (1,2,3):
  h=.2*sqrt(j)
  for i in range(1,121):
   if not minimum-1e-9<=h*i<=1.5*minimum+1e-9:continue
   for q in (i-1,i+1):
    for a,b,c,z in product(range(-1,2),range(-1,2),range(-1,2),range(5)):
     result.add(((q if j>=2 else 0)+a,(q if j==3 else 0)+b,z,q+c-50))
 return result
def axial(d):
 a,r=divmod(abs(d),5)
 return a+min(r,6-r)
out=[]
groups={8:radial_sites(8),16:radial_sites(16)}
for k,sites in [*groups.items(),('both',groups[8]|groups[16])]:
 dist=paths([(x,y,z) for x,y,z,w in sites])
 depth=max(dist[x,y,z]+axial(w) for x,y,z,w in sites)
 assert depth<60
 print(k,len(sites),depth)
 out.append(dict(band=k,sites=len(sites),radius=depth))
Path('delay.json').write_text(json.dumps(out,indent=1))
