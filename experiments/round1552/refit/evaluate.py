from pathlib import Path
import csv,json,statistics
base=Path('../../round1550/matched')
refs={(int(r['seed']),int(r['rep']),float(r['eps'])):r for r in csv.DictReader(open(base/'summary.csv'))}
rows=[];checks=[]
for f in sorted(Path('results').glob('*/*/*.out')):
 rep=int(f.parts[1]);seed=int(f.stem.split('_')[-1])
 prev=json.loads((Path('../../round1519/repeats')/f.with_suffix('.json')).read_text())
 raw=json.loads((Path('../../round1434/spatial/results')/f.parent.name/f.name).read_text())['rows']
 for i,(e,r,m) in enumerate(zip([.003,.01],json.loads(f.read_text()),prev,strict=True)):
  x=raw[15+4*i]
  y=refs[seed,rep,e]
  for k in ['lam','B']:checks.append(abs(r[k]-m[k]))
  assert all(r[k]==m[k] for k in ['accepted','exact'])
  good=m['readout'] and abs((r['B']/x['truthB'])**.5-1)<.01 and x['retention']>=.5 and x['charge']<.001 and x['energy']<=1e-5 and x['core']
  def passed(v):return bool(good and v is not None and abs(v-1)<.01 and float(y['matchedGap'])<=.05 and float(y['matchedRate'])<=.0005)
  assert passed(r['lam'])==(y['matchedPass']=='True')
  rows.append(dict(seed=seed,rep=rep,eps=e,old=passed(r['lam']),new=passed(r.get('value')),**r))
assert len(rows)==64 and max(checks)<1e-8
print(len(rows),'observations',len(checks),'checks',max(checks))
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
for e in [.003,.01]:
 g=[r for r in rows if r['eps']==e]
 print(e,sum(r['old'] for r in g),sum(r['new'] for r in g),*[statistics.median(abs(r[k]-1) for r in g if k in r) for k in ('lam','value','stationary')])
 for r in g:
  if not r['old'] or not r['new']:print(r)
