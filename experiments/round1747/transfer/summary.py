from collections import defaultdict
from pathlib import Path
for run in [1745,1747]:
 g=defaultdict(list)
 for line in Path(f'../../round{run}/transfer/snapshot.txt').read_text().splitlines():
  family,tag,site,n,valid,peak,ppm,long=line.split()
  if tag.startswith('1.25_0.5_0.125_1_1_'):
   g[family,int(n)].append((tag,site,valid,float(peak),float(ppm)))
 for k,v in sorted(g.items()):
  print(run,*k,len(v)//2,sum(r[2]!='True' for r in v),max(r[3] for r in v),max(r[4] for r in v))
