from pathlib import Path
import csv,json,collections
files=sorted(Path('results/1356').glob('*/*.out'))
groups=collections.defaultdict(list);rows=[]
for f in files:
 a=json.loads(f.read_text())
 old=json.loads((Path('../../round1399/covariance')/f).read_text())
 assert len(a)==10
 for x,r in zip(a,old,strict=True):
  for k,v in r.items():assert x[k]==v or abs(x[k]-v)<1e-8
  groups[x['h'],x['dt'],x['noise'],x['contrast']].append(x)
 rows+=a
print(len(files),'of 24 batches',len(rows),'R1399 checks')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k,g in sorted(groups.items()):
  print(k,len(g),'original adjusted pooled both pooledJoint bothJoint',*[sum(x[j] for x in g) for j in ('original','hit','pooled','both','pooledJoint','bothJoint')],*[max((x[j] for x in g if x['valid']),default=None) for j in ('bothError','bothSplit')])
