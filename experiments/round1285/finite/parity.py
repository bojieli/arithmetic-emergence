from pathlib import Path
import csv,math
rows=list(csv.DictReader(Path('summary.csv').open()))
for det in ['average','slice']:
 for m in ['ordinary','central']:
  a=[x for x in rows if x['detector']==det and x['clock']==m]
  for k in ['odd','even']:
   p=[]
   for x,y in zip(a[::2],a[1::2]):
    assert all(x[t]==y[t] for t in ['h','dt','seed']) and float(x['eps'])==2*float(y['eps'])
    p.append(math.log2(float(x[k])/float(y[k])))
   print(det,m,k,len(p),min(p),max(p))
