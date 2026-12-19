from pathlib import Path
import csv,json
rows=[]
files=list(Path('results').glob('1392/*/*.out'))
for f in files:
 data=json.loads(f.read_text())
 assert len(data)==6
 rows.extend(data)
assert len(set((x['h'],x['dt'],x['seed'],x['stop'],x['eps']) for x in rows))==len(rows)
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for key in sorted(set((r['stop'],r['eps'],r['h'],r['dt'],r['seed']==3001) for r in rows)):
  g=[r for r in rows if (r['stop'],r['eps'],r['h'],r['dt'],r['seed']==3001)==key]
  print(*key,len(g),'readable reduced passed',*(sum(x[k] for x in g) for k in ['valid','reduced','passed']),'max gaps',*(max((x[k] for x in g if k in x),default=None) for k in ['siteGap','observerGap']))
