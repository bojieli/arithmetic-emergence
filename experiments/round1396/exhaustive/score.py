from pathlib import Path
import csv,json,collections
files=sorted(Path('results/1351').glob('*/*.out'))
rows=[];checks=[];groups=collections.defaultdict(list)
for f in files:
 a=json.loads(f.read_text())
 assert len(a)==500
 old=json.loads((Path('../../round1395/missing')/f).read_text())
 for x in a:
  if x['loss']==124:
   r,=[v for v in old if (v['eps'],v['noise'])==(x['eps'],x['noise'])]
   for k,v in r.items():
    if v is None or isinstance(v,bool):assert x[k]==v
    else:checks.append(abs(x[k]-v))
  groups[x['h'],x['dt'],x['eps'],x['noise']].append(x)
 rows+=a
print(len(files),'of 4 batches',len(rows),'masks',len(checks),'checks',max(checks,default=None))
assert max(checks,default=0)<1e-7
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k,g in sorted(groups.items()):
  for key in ['loss','label']:assert sorted(x[key] for x in g)==list(range(125))
  print(k,'affected accepted wrong hit worst RMS',sum(x['affected'] for x in g),sum(x['accepted'] for x in g),sum(x['accepted'] and not x['exact'] for x in g),sum(x['hit'] for x in g),max((x['rms'] for x in g if x['accepted']),default=None))
