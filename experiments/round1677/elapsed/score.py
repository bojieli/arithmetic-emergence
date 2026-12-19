from pathlib import Path
import csv,json
files=sorted(Path('results').glob('*/*/*.out'));rows=[]
for f in files:
 _,h,d,_,_,seed=f.stem.split('_')
 ref=Path('../../round1675/sine/results/1664')/f.parent.name/f.name
 for r in json.loads(f.read_text()):
  if ref.exists():
   peak=max(t['maximum'] for t in json.loads(ref.read_text()) if t['site']==r['site'] and t['degree']==5)
   assert abs(peak-max(r['scores'][0]['raw']))<1e-4
  metrics={k:max(max(t[k]) for t in r['scores']) for k in ('raw','incident','late','short')}
  rows.append(dict(seed=int(seed),h=float(h),dt=float(d),passed=r['valid'] and metrics['incident']<=500,**metrics,**r))
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:print(*[r[k] for k in ('seed','site','passed','raw','incident','late','short','peak')])
