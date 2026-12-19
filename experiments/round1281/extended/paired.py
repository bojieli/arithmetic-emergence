import csv
from statistics import median
from collections import defaultdict
from pathlib import Path
a=defaultdict(dict)
for x in csv.DictReader(Path('summary.csv').open()):
 if int(x['full']):
  a[int(x['ell']),int(x['seed']),int(x['direction'])][float(x['h']),float(x['dt'])]=x
assert len(a)==288 and all(len(g)==3 for g in a.values())
for l in (1,2,3):
 grids=[(1,.125),(1,.0625),(.5,.0625)]
 b=[g for (ell,_,_),g in a.items() if ell==l]
 for h in grids:
  r=[g[h] for g in b]
  print(l,h,'early,peak,end above 2',*[sum(float(x[k])>2 for x in r) for k in ('early','peak','final')],'median peak',median(float(x['peak']) for x in r),'median time',median(float(x['time']) for x in r))
 for h,j in zip(grids,grids[1:]):
  pairs=[(float(g[h]['peak']),float(g[j]['peak'])) for g in b]
  d=[abs(x/y-1) for x,y in pairs]
  print(l,h,j,'max change',max(d),'flags',sum(x>.05 for x in d),'crossings',sum((x>2)!=(y>2) for x,y in pairs))
