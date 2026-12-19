from pathlib import Path
import csv,json,statistics
table=Path('../../round1551/transfer/summary.csv')
refs={(int(r['seed']),float(r['h']),float(r['eps'])):r for r in csv.DictReader(open(table))} if table.exists() else {}
rows=[];seen=set();checks=[]
for f in sorted(Path('results/1516').glob('*/*.out')):
 _,h,_,_,_,seed=map(float,f.stem.split('_'))
 seed=int(seed)
 if (seed,h,.012) not in refs:continue
 assert (seed,h) not in seen
 seen.add((seed,h))
 meta=json.loads((Path('../../round1517/prospective')/f.with_suffix('.json')).read_text())
 raw=json.loads((Path('../../round1516/transfer/results')/f.parent.name/f.name).read_text())['rows']
 for i,(e,r,m) in enumerate(zip([.002,.0045,.008,.012],json.loads(f.read_text()),meta,strict=True)):
  x=raw[13+2*i];y=refs[seed,h,e]
  assert x['eps']==e and x['noise']==1e-5
  for k in ['lam','B']:
   assert (r[k] is None)==(m[k] is None)
   if r[k] is not None:checks.append(abs(r[k]-m[k]))
  assert all(r[k]==m[k] for k in ['accepted','exact'])
  good=bool(m['readout'] and r['B'] and r['B']>0 and abs((r['B']/x['truthB'])**.5-1)<.01 and x['retention']>=.5 and x['charge']<.001 and x['energy']<=1e-5 and x['core'])
  timing=bool(y['matchedgap'] and float(y['matchedgap'])<=.05 and float(y['matchedrate'])<=.0005)
  read=bool(y['adjusted'] and float(y['adjusted'])<.05)
  def passed(v):return bool(good and read and timing and v is not None and abs(v-1)<.01)
  assert passed(r['lam'])==(y['matchedPass']=='True')
  rows.append(dict(seed=seed,h=h,eps=e,other=good,read=read,timing=timing,old=passed(r['lam']),new=passed(r.get('value')),**r))
assert max(checks,default=0)<1e-8
print(len(seen),'of 24 batches',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for h,e in sorted({(r['h'],r['eps']) for r in rows}):
  g=[r for r in rows if (r['h'],r['eps'])==(h,e)]
  print(h,e,len(g),*[sum(r[k] for r in g) for k in ['accepted','exact','other','read','timing','old','new']],sum(abs(r['value']-1)<.001 for r in g if r['accepted']),'lost',[r['seed'] for r in g if r['old'] and not r['new']])
