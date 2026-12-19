from pathlib import Path
import csv,json
rows=[]
for f in sorted(Path('results').glob('*/*/*.out')):
 rows.extend(json.loads(f.read_text()))
assert len(set((x['run'],x['mode'],x['h'],x['dt'],x['beta'],x['start']) for x in rows))==len(rows)
print(len(rows)//4,'of 48 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in sorted(rows,key=lambda r:(r['run'],r['h'],r['dt'],r['beta'])):
  if r['start']==15000:print(r['run'],r['mode'],*(round(r[k],7) for k in ('h','dt','beta','peak','envelope','modulus','cos')))
