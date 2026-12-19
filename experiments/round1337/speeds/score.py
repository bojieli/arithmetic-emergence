from jobs import schedule
from pathlib import Path
import csv,json,math,collections
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==48
rows=[];seen=set();hashes=set()
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,profile,probe,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 assert data['sha256'] not in hashes
 hashes.add(data['sha256'])
 assert len(data['rows'])==10
 for i,x in enumerate(data['rows']):
  assert (x['h'],x['dt'],x['seed'],x['eps'],x['noise'],x['lam'])==(h,d,seed,.01,[1e-6,1e-5][i%2],[.3125,.4375,.53125,.59375,.65625][i//2])
  assert x["truthB"]==profile/1000
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert x['joint']==(x['identified'] and x['timing'] and x['physical'])
  x['bias']=None if x['estimate'] is None else x['estimate']-x['lam']
  x['parameters_graph']=x['identified'] and x['inferred']
  rows.append(x)
print(len(seen),'of 48 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 print('worst energy',max(x['energy'] for x in rows))
 groups=collections.defaultdict(list)
 for x in rows:groups[x['truthB'],x['lam'],x['noise'],x['h'],x['dt']].append(x)
 keys='parameters_graph identified accepted exact inferred readout timing physical joint'.split()
 for k,g in sorted(groups.items()):
  print(*k,len(g),'worst error',max((abs(x['bias']) for x in g if x['bias'] is not None),default=None),','.join(keys),*[sum(x[v] for x in g) for v in keys])

base=Path('../../round1334/continuous/summary.csv')
if rows and base.exists():
 def key(x):return tuple(float(x[k]) for k in ('seed','h','dt','noise','lam'))
 controls={key(x):x for x in csv.DictReader(base.open())}
 arms=collections.defaultdict(dict)
 for x in rows:arms[key(x)][x['truthB']]=x
 pairs=[]
 for k,a in arms.items():
  if len(a)<2 or k not in controls:continue
  lo,hi,b=a[.76],a[1.14],controls[k]
  pairs.append(dict(zip(('seed','h','dt','noise','lam'),k),fixed_drop=lo['retention']-hi['retention'],scaled_change=abs(lo['scaled']-hi['scaled']),baseline=float(b['retention']),low=lo['retention'],high=hi['retention'],pair_low=lo['firstpair'],pair_base=float(b['firstpair']),pair_high=hi['firstpair'],joint_low=lo['joint'],joint_base=b['joint'],joint_high=hi['joint']))
 if pairs:
  with open('paired.csv','w') as f:
   w=csv.DictWriter(f,pairs[0]);w.writeheader();w.writerows(pairs)
  print('matched rows including both noises',len(pairs),'min fixed drop',min(x['fixed_drop'] for x in pairs),'scaled flags',sum(x['scaled_change']>.01 for x in pairs))
