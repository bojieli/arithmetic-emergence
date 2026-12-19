from pathlib import Path
import csv,json,collections
files=sorted(Path('results/1351').glob('*/*.out'))
groups=collections.defaultdict(list);checks=[];rows=[]
for f in files:
 old=json.loads((Path('../../round1395/missing')/f).read_text())
 a=json.loads(f.read_text())
 assert len(a)==20 and len({(x['width'],x['eps'],x['noise']) for x in a})==20
 for x in a:
  if x['width']==6:
   ref,=[r for r in old if (r['noise'],r['eps'])==(x['noise'],x['eps'])]
   for k,v in ref.items():
    if v is None or isinstance(v,bool):assert x[k]==v
    else:checks.append(abs(v-x[k]))
  groups[x['width'],x['noise'],x['h']==.25].append(x)
 rows.extend(a)
print(len(files),'of 29 batches',len(checks),'checks',max(checks,default=None))
assert max(checks,default=0)<1e-7
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k,g in sorted(groups.items()):
  print(k,len(g),'accepted wrong hit worst accepted RMS',sum(x['accepted'] for x in g),sum(x['accepted'] and not x['exact'] for x in g),sum(x['hit'] for x in g),max((x['rms'] for x in g if x['accepted']),default=None))
