import csv,collections,json,statistics
from pathlib import Path
rows=[];traces={};base={};groups=collections.defaultdict(list)
files=sorted(Path('results').glob('1357/*/*.out'))
for f in files:
 a=json.loads(f.read_text())
 assert len(a)==5
 for x in a:
  h,d,s,e=[x[k] for k in ['h','dt','seed','eps']]
  assert (h,d,s,e) not in traces
  z=traces[h,d,s,e]=x.pop('trace')
  if e==0:
   assert max(abs(t-v) for t,v in zip(z,base.setdefault((h,d),z)))<1e-10
  groups[h,d,e].append(x);rows.append(x)
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k,g in sorted(groups.items()):
  c=[x['cross'] for x in g if x['cross'] is not None]
  print(k,len(g),'crossed',len(c),'first range',min(c,default=None),max(c,default=None),'near control',sum(x['cross'] is not None and x['base'] is not None and abs(x['base']-x['cross'])<1500 for x in g),'phase,loss',sum(x['phase'] is not None for x in g),sum(x['loss'] is not None for x in g))
 for h,d in [(1,.125),(.5,.0625)]:
  diffs=[max(abs(x-y) for x,y in zip(z,traces[1,.0625,s,e])) for (a,b,s,e),z in traces.items() if (a,b)==(h,d) and (1,.0625,s,e) in traces]
  print('100-unit sampled differences vs 1,.0625',h,d,len(diffs),max(diffs,default=None))
