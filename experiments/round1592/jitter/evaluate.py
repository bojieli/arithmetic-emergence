from pathlib import Path
import csv,json
def key(r):return (int(r['seed']),float(r['h']),float(r['dt']),float(r['target']),r['loc'])
refs={key(r):r for r in csv.DictReader(open('../../round1591/ratio/summary.csv'))}
seen=set();rows=[]
for p in sorted(Path('results/1560').glob('*/*.out')):
 g=json.loads(p.read_text())
 if not all(key(r) in refs for r in g):continue
 assert p.name not in seen and len(g)==15
 seen.add(p.name)
 for r in g:
  assert abs(r['fixed']-float(refs[key(r)]['fixed']))<1e-6
  rows.append(r)
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in sorted({key(r)[1:] for r in rows}):
  g=[r for r in rows if key(r)[1:]==k]
  print(k,len(g),'mean fraction',sum(r['fraction'] for r in g)/len(g),'smooth rejects',sum(r['smooth']>500 for r in g),'min median, min smooth',min(r['median'] for r in g),min(r['smooth'] for r in g))
