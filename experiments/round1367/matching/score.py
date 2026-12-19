from pathlib import Path
import csv,json
files=sorted(Path('results').glob('*/*/*.out'))
rows={}
for f in files:
 for x in json.loads(f.read_text()):
  run=f.parents[1].name
  key=(run,x['h'],x['dt'],x['eps'],x['end'],x['pct'])
  assert key not in rows
  rows[key]=dict(run=run,**x)
print(len(files),'of 48 batches')
assert len(rows)==4*len(files)
for k,x in sorted(rows.items()):
 ref=rows.get((*k[:-1],100))
 x['ratio']=x['near']/ref['near'] if ref else None
 if k[-1]==100 and k[0]=='1366':
  alt=rows.get(('1364',*k[1:]))
  if alt:assert abs(x['near']-alt['near'])<1e-10
 if k[4]==15000 and not k[3]:print(k,'ordinary,peak,near,ratio,coherence,drift,combined',*[x[s] for s in ['ordinary','peak','near','ratio','coherence','drift','combined']])
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,next(iter(rows.values())));w.writeheader();w.writerows(rows.values())
