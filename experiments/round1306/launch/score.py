from pathlib import Path
import csv,json,math
rows=[];seen=set()
for f in sorted(Path('results').glob('*/*.out')):
 a=json.loads(f.read_text())
 b=json.loads((Path('../../round1298/weak')/f).read_text())['rows']
 assert len(a)==10 and f.name not in seen
 seen.add(f.name)
 for x,y in zip(a,[r for r in b if r['window']==0],strict=True):
  assert all(x[k]==y[k] for k in ('seed','h','dt','eps','noise','inferred','exact','accepted'))
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  rows.append(x)
print(len(seen),'of 72 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 def summarize(a):
  valid=[r for r in a if r['inferred'] and r['bands'] and r['readable']]
  print(len(a),'accept, infer, bands, readable, readout, timing',*[sum(r[k] for r in a) for k in ('accepted','inferred','bands','readable','readout')],sum(max(r['pair'],r['individual'])<=.0005 for r in valid),'max age error, pair ppm',max((r['error'] for r in valid),default=None),max((r['pair']*1e6 for r in valid),default=None))
 for e,n in sorted(set((r['eps'],r['noise']) for r in rows)):
  a=[r for r in rows if (r['eps'],r['noise'])==(e,n)]
  print(e,n,end=' ');summarize(a)
  if e==.001 and n==1e-6:
   for h,d in sorted(set((r['h'],r['dt']) for r in a)):
    print('grid',h,d,end=' ');summarize([r for r in a if (r['h'],r['dt'])==(h,d)])
 for pilot in [True,False]:
  print('pilot',pilot,end=' ');summarize([r for r in rows if (r['seed']==108)==pilot and r['eps']==.001 and r['noise']==1e-6])
