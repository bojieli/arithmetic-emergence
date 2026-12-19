from pathlib import Path
import csv,json
from fractions import Fraction
files=sorted(Path('results').glob('*/*/*.out'))
rows=[]
for f in files:
 _,h,d,_,_,seed=f.stem.split('_')
 for r in json.loads(f.read_text()):
  (a,b),(c,e)=r.pop('increments')
  l=Fraction(a)*Fraction(e);v=Fraction(c)*Fraction(b)
  cert=min(l,v)*2000**2<max(l,v)*1999**2
  assert cert==(r['fixed']>500)
  rows.append(dict(seed=int(seed),h=float(h),dt=float(d),design=seed=='3801' and float(h)==.5 and float(d)==.125,qualifies=cert and r['valid'],**r))
print(len(files),'of 24 batches')
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for r in rows:print(*r.values())
