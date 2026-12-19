from jobs import schedule
from pathlib import Path
import csv,json,math,collections
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==24
checks=[];rows=[];seen=set();hashes=set();grouped={}
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,profile,probe,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 assert data['sha256'] not in hashes
 hashes.add(data['sha256'])
 grouped.setdefault(seed,{})[probe]=data
 assert len(data['rows'])==20
 for i,x in enumerate(data['rows']):
  assert (x['h'],x['dt'],x['seed'],x['eps'],x['noise'],x['lam'])==(h,d,seed,[0,.001,.003,.006,.01][i%10//2],[1e-6,1e-5][i%2],1.)
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert x['joint']==(x['identified'] and x['timing'] and x['physical'])
  x['bias']=None if x['estimate'] is None else x['estimate']-x['lam']
  assert x["stop"]==[14700,29400][i//10]
  assert x['scale']==s and x['truthB']==.95/s**2
  x['retained']=x['retention']>=.5
  x['homologous']=x['scaled']>=.5
  x['both']=x['joint'] and x['homologous']
  x['profileCode']=probe
  rows.append(x)
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 print('worst energy',max(x['energy'] for x in rows))
 groups=collections.defaultdict(list)
 for x in rows:groups[x['profileCode'],x['stop'],x['scale'],x['eps'],x['noise'],x['h'],x['dt']].append(x)
 keys='identified accepted exact inferred readout timing retained homologous physical joint both'.split()
 for k,g in sorted(groups.items()):
  print(*k,len(g),'worst error',max((abs(x['bias']) for x in g if x['bias'] is not None),default=None),','.join(keys),*[sum(x[v] for x in g) for v in keys])

import statistics
cal=[]
for x in rows:
 if x['stop']!=29400 or x['noise']!=1e-6 or x['eps']<.003:continue
 for tag in ['coarse','fine','pred']:
  good=bool(x['identified'] and x['readout'] and x['retention']>=.5 and x['charge']<.001 and x['energy']<=1e-5 and x['core'])
  gap=rate=None
  if x['readable']:
   gap=max(x[tag+j+'Gap'] for j in ('site','observer'))
   rate=max(x[tag+j+k] for j in ('site','observer') for k in ['Individual','Pair'])
  cal.append(dict(code=x['profileCode'],seed=x['seed'],h=x['h'],eps=x['eps'],table=tag,other=good,gap=gap,rate=rate,passed=bool(good and gap<=.05 and rate<=.0005)))
if cal:
 with open('calibration.csv','w') as f:
  w=csv.DictWriter(f,cal[0]);w.writeheader();w.writerows(cal)
 def key(x):return x['eps'],x['code'],x['table']
 for k in sorted(set(map(key,cal))):
  g=[r for r in cal if key(r)==k]
  z=[r['gap'] for r in g if r['gap'] is not None]
  print(k,len(g),'readable, passes, median gap',len(z),sum(r['passed'] for r in g),statistics.median(z) if z else None)

matched=0
for seed,g in sorted(grouped.items()):
 if len(g)<3:continue
 for j in [0,2]:
  checks.extend(abs(x-y) for u,v in zip(g[1]['launch'],g[j]['launch'],strict=True) for x,y in zip(u,v,strict=True))
  for i in (0,1,10,11):
   a,b=g[1]['rows'][i],g[j]['rows'][i]
   assert all(a[k]==b[k] for k in a if k!='profileCode')
 matched+=1
 print('energy increments',seed,*[g[j]['rows'][8]['initial']-g[j]['rows'][0]['initial'] for j in range(3)])
print('matched',matched,len(checks),max(checks,default=0))
assert max(checks,default=0)<1e-12
if len(seen)==24:assert matched==8 and len(checks)==30000

comparisons=[]
for seed,g in sorted(grouped.items()):
 if len(g)!=3:continue
 for i in [14,16,18]:
  a=[g[j]['rows'][i] for j in range(3)]
  rec=dict(seed=seed,eps=a[0]['eps'])
  for loc in ['site','observer']:
   gaps=[r.get('pred'+loc+'Gap') for r in a]
   rec[loc+'Spread']=max(gaps)-min(gaps) if None not in gaps else None
   for j,v in enumerate(gaps):rec[loc+str(j)]=v
  for j,r in enumerate(a):rec['energy'+str(j)]=r['initial']-g[j]['rows'][10]['initial']
  comparisons.append(rec)
if comparisons:
 with open('spread.csv','w') as f:
  w=csv.DictWriter(f,comparisons[0]);w.writeheader();w.writerows(comparisons)
 for eps in [.003,.006,.01]:
  a=[r for r in comparisons if r['eps']==eps]
  for loc in ['site','observer']:
   v=[r[loc+'Spread'] for r in a if r[loc+'Spread'] is not None]
   print('spread',eps,loc,len(a),len(v),sum(x>.002 for x in v),statistics.median(v) if v else None)
