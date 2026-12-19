from pathlib import Path
import csv,json
rows=[]
for f in sorted(Path('results').glob('1383/*/*.out')):
 rows.extend(json.loads(f.read_text()))
assert len(set((x['h'],x['dt'],x['beta'],x['mode']) for x in rows))==len(rows)
print(len(rows)//4,'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for key in sorted(set((r['h'],r['dt'],r['mode']) for r in rows)):
  a=[r for r in rows if (r['h'],r['dt'],r['mode'])==key]
  print(key,len(a),'improved',sum(r['linear']<r['constant'] for r in a),'peak at .32',[r['peak'] for r in a if r['beta']==.32],'correct',sum(r['forecast']==r['actual'] for r in a))
