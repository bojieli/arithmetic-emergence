from pathlib import Path
import csv,json
rows=[]
for f in sorted(Path('results').glob('1383/*/*.out')):
 rows.extend(json.loads(f.read_text()))
assert len(set((x['h'],x['dt'],x['beta'],x['carrier'],x['start']) for x in rows))==len(rows)
print(len(rows)//4,'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in sorted(rows,key=lambda r:(r['h'],r['dt'],r['beta'])):
  if r['start']==15000:print(*(round(r[k],6) for k in ('h','dt','beta','carrier','peak','unforced','amplitude','real','imag','distance')))
