from pathlib import Path
import csv,json
files=sorted(Path('results').glob('*/*/*.out'));rows=[]
for f in files:
 _,h,d,_,_,seed=f.stem.split('_')
 ref=Path('../../round1644/transfer/results/1642')/f.parent.name/f.name
 for r in json.loads(f.read_text()):
  if ref.exists():
   r['agreement']=abs(r['first']-max(b['maximum'] for b in json.loads(ref.read_text()) if b['site']==r['site'] and b['eps']==r['eps']))
  rows.append(dict(seed=int(seed),h=float(h),dt=float(d),**r))
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for r in rows:
  if r['eps'] in (.01,.04):print(r)
