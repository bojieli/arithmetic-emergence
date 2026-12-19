from pathlib import Path
import csv,json
rows=[]
files=list(Path('results').glob('1392/*/*.out'))
for f in files:rows.extend(json.loads(f.read_text()))
assert len(set((x['h'],x['dt'],x['seed'],x['stop'],x['location']) for x in rows))==len(rows)
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 print('max check',max(x['check'] for x in rows))
 for t in [29400,36750]:
  for loc in ['site','observer']:
   g=[x for x in rows if x['stop']==t and x['location']==loc]
   print(t,loc,len(g),'missing',len(files)-len(g),'frozen rate possible joint',*(sum(x[k] for x in g) for k in ['frozen','rate','joint']),'rescued',sum(x['rate'] and not x['frozen'] for x in g),'min bound',min((x['bound'] for x in g),default=None))
