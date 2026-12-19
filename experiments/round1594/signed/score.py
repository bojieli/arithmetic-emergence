from pathlib import Path
from jobs import schedule
import csv,json
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set();rows=[];pairs=[];zero={}
def key(r):return int(r['seed']),float(r['h']),float(r['dt']),r['loc']
refs={key(r):r for r in csv.DictReader(open('../../round1591/ratio/summary.csv')) if float(r['target'])==.65625}
for p in sorted(Path('results').glob('*/*.out')):
 _,h,d,_,_,seed=expected[p.name]
 assert p.name not in seen
 raw=json.loads(p.read_text())
 ref=json.loads((Path('../../round1560/heldout/results')/p.parent.name/p.name).read_text())
 assert raw['reference']==ref['sha256'] and len(raw['rows'])==10
 if any((seed,h,d,l) not in refs for l in ['exact','remote']):continue
 seen.add(p.name)
 zero.setdefault((h,d),set()).add(raw['zero'])
 info=dict(seed=seed,h=h,dt=d,delta=raw['delta'])
 for j,r in enumerate(raw['rows']):
  loc=r['loc']
  assert (loc,r['eps'])==(['core','remote'][j//5],[0,-.005,.005,-.01,.01][j%5])
  if r['eps']==.01 and raw['delta']<1e-8 and r['readable']:
   prev=refs[seed,h,d,'exact' if loc=='core' else loc]
   assert all(abs(r[k]-float(prev[k]))<1e-3 for k in ['fixed','scan'])
  rows.append(dict(info,**r))
 for pair in raw['pairs']:
  pairs.append(dict(info,**pair))
print(len(seen),'of 24 batches')
for name,data in [('summary',rows),('scaling',pairs)]:
 if data:
  with open(name+'.csv','w') as f:
   w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in data))));w.writeheader();w.writerows(data)
for k,hashes in sorted(zero.items()):
 g=[r for r in rows if (r['h'],r['dt'])==k]
 print(k,'zero hashes',len(hashes),'worst reference difference',max(r['delta'] for r in g),'max energy drift',max(r['energy'] for r in g),'max charge drift',max(r['charge'] for r in g),'unreadable',sum(not r['readable'] for r in g))
 for loc in ['core','remote']:
  p=[r for r in pairs if (r['h'],r['dt'])==k and r['loc']==loc]
  z=next(r for r in g if r['loc']==loc and r['eps']==0)
  print(loc,'zero ppm',z.get('scan'),z.get('smooth'),'even dominates and scales',sum(r['even']>r['odd'] and r['ratio'] is not None and 3<=r['ratio']<=5 for r in p),'of',len(p))
