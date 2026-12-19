from pathlib import Path
import csv,json
def key(x):return tuple(float(x[k]) for k in ['h','dt','eps','seed'])
refs={(key(r),r['location']):float(r['peak']) for r in csv.DictReader(open('../../round1391/transfer/summary.csv'))}
files=list(Path('results').glob('1343/*/*.out'))
rows=[];checks=[]
for f in files:
 data=json.loads(f.read_text());assert len(data)==12
 for r in data:
  if r['spacing']==1:
   for loc in ['site','observer']:
    if loc+'Baseline' in r:checks.append(abs(refs[key(r),loc]-r[loc+'Baseline']))
 rows.extend(data)
assert len(rows)==len(set((key(r),r['spacing']) for r in rows))
assert max(checks,default=0)<1e-7
print(len(files),'of 24',len(checks),'checks',max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 def group(r):return r['eps'],r['h'],r['dt'],r['spacing']
 for k in sorted(set(map(group,rows))):
  g=[r for r in rows if group(r)==k and r['seed']!=145]
  print(*k,len(g),'valid passes',*(sum(x[j] for x in g) for j in ['valid','passed']),'max gaps, rates',*(max((r[j] for r in g if j in r),default=None) for j in ['siteGap','observerGap','siteRate','observerRate']))
