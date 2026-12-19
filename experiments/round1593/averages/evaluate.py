import csv,json,math
from pathlib import Path
def key(r):return (int(r['seed']),float(r['h']),float(r['dt']),float(r['target']),r['loc'])
refs={key(r):r for r in csv.DictReader(open('../../round1591/ratio/summary.csv'))}
seen=set();rows=[]
for p in sorted(Path('results/1560').glob('*/*.out')):
 g=json.loads(p.read_text())
 if not all(key(r) in refs for r in g):continue
 oracle=json.loads((Path('../../round1587/minimax')/p).read_text())
 assert p.name not in seen and len(g)==15
 seen.add(p.name)
 for r in g:
  assert abs(r['avg0']-float(refs[key(r)]['scan']))<1e-6
  assert abs(-math.expm1(-.5e-6*(r['first']+r['second']))*1e6-r['avg0'])<1e-6
  if r['loc']!='exact':
   old,=[a for a in oracle if a['loc']==r['loc'] and a['target']==r['target'] and a['interval']=='all']
   assert abs(r['opt0']-1e6*old['upper'])<1e-5
  rows.append(r)
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in sorted({key(r)[1:] for r in rows}):
  g=[r for r in rows if key(r)[1:]==k]
  print(k,len(g),'24 unit ratio and fixed passes',*[sum(r[l]<=500 for r in g) for l in ['avg24','opt24']],'maxima',*[round(max(r[l] for r in g),3) for l in ['avg0','raw24','avg24','opt24']])
