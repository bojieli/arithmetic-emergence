from pathlib import Path
import csv,json
files=sorted(Path('results/1382').glob('*/*.out'))
rows=[];checks=[]
for f in files:
 a=json.loads(f.read_text())
 assert len(a)==10
 if a[0]['beta']==1:
  old,=Path('../../round1400/pooled/results/1356').glob('*/'+f.name.replace('_3_100_','_3_1_'))
  for x,y in zip(a,json.loads(old.read_text()),strict=True):
   for k in ('local','effective','bothError','bothSplit','pooledSplit','pooledError'):
    if y[k] is None:assert x[k]==None
    else:checks.append(abs(x[k]-y[k]))
 rows+=a
print(len(files),'of 24 batches',len(checks),'speed checks',max(checks,default=None))
assert max(checks,default=0)<1e-7
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for x in sorted(rows,key=lambda v:(v['beta'],v['h'],v['dt'])):
  if x['contrast']==.15:print(*[x[k] for k in ('beta','h','dt','noise','accepted','original','both','oldJoint','bothJoint','bothError')])
