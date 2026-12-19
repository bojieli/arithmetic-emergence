from pathlib import Path
import csv,json
rows=[];checks=[]
files=list(Path('results').glob('1392/*/*.out'))
for f in files:
 data=json.loads(f.read_text())
 assert len(data)==24
 rows.extend(data)
 ref=Path('../../round1423/spacing')/f
 if ref.exists():
  for a,b in zip([r for r in json.loads(ref.read_text()) if r['spacing']==5],[r for r in data if r['spacing']==5],strict=True):
   for k,v in a.items():
    if isinstance(v,bool):assert b[k]==v
    else:checks.append(abs(v-b[k]))
assert len(set((x['h'],x['dt'],x['seed'],x['stop'],x['eps'],x['spacing']) for x in rows))==len(rows)
assert max(checks,default=0)<1e-7
print(len(files),'of 24 batches',len(checks),'checks',max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 def key(r):return r['stop'],r['eps'],r['h'],r['dt'],r['seed']==3001,r['spacing']
 for k in sorted(set(map(key,rows))):
  g=[r for r in rows if key(r)==k]
  print(*k,len(g),'valid passed',*(sum(x[j] for x in g) for j in ['valid','passed']),'max gaps and rates',*(max((x[j] for x in g if j in x),default=None) for j in ['siteGap','observerGap','siteRate','observerRate']))
