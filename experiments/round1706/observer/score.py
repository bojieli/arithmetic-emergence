from pathlib import Path
import csv,json
files=sorted(Path('results').glob('*/*/*.out'));rows=[]
print(len(files),'of 24 batches')
for f in files:
 ref=Path('../../round1703/average')/f
 for r in json.loads(f.read_text()):
  if ref.exists() and 'clean' in r:
   clean=next(t for t in json.loads(ref.read_text()) if t['site']=='sensor' and t['arm']==r['arm'])
   assert abs(r['clean']-max(clean['standard']))<1e-5 and abs(r['cleanShort']-max(clean['short']))<1e-5
  rows.append(r)
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for key in sorted({(r['h'],r['dt'],r['noise'],r['seed']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'],r['noise'],r['seed'])==key]
  assert len(g)==5
  print(key,[r['arm'] for r in g if not r.get('passed')],*[max((r[k] for r in g if k in r),default=None) for k in ('maximum','deviation','late','short')])
