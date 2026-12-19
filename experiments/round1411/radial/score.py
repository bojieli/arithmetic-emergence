from pathlib import Path
import csv,json
rows=[]
for f in sorted(Path('results').glob('1383/*/*.out')):
 rows.extend(json.loads(f.read_text()))
assert len(set((x['h'],x['dt'],x['beta'],x['radius']) for x in rows))==len(rows)
print(len(rows)//4,'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 print('maximum derivative ratio error',max(x['error'] for x in rows if x['radius']==x['h']))
 for r in sorted(rows,key=lambda r:(r['h'],r['dt'],r['beta'])):
  if r['radius']==10:print(*(round(r[k],7) for k in ('h','dt','beta','ref','peak','real','imag','modulus')))
