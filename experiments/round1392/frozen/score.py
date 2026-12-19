from jobs import schedule
from pathlib import Path
import csv,json,math,collections
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==24
checks=[];rows=[];seen=set();hashes=set()
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,profile,probe,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 assert data['sha256'] not in hashes
 hashes.add(data['sha256'])
 assert len(data['rows'])==20
 for x,y in zip(data['rows'][:10],data['rows'][10:],strict=True):
  for k in ['accepted','exact','inferred','identified','estimate','B','bands']:
   assert x[k]==y[k]
  for k in ['charge','ordinary','central','firstpair','siteRate','siteGap','siteAdjusted','observerRate','observerGap','observerAdjusted','individual','pair','error']:
   if x[k]!=None:assert x[k]<=y[k]+1e-8
  assert x['retention']>=y['retention']-1e-10
 for i,x in enumerate(data['rows']):
  assert (x['h'],x['dt'],x['seed'],x['eps'],x['noise'],x['lam'])==(h,d,seed,[0,.001,.003,.006,.01][i%10//2],[1e-6,1e-5][i%2],1.)
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert x['joint']==(x['identified'] and x['timing'] and x['physical'])
  x['bias']=None if x['estimate'] is None else x['estimate']-x['lam']
  assert x["stop"]==[29400,36750][i//10]
  assert x['scale']==s and x['truthB']==.95/s**2
  x['retained']=x['retention']>=.5
  x['homologous']=x['scaled']>=.5
  x['both']=x['joint'] and x['homologous']
  assert x['adjusted']==(x['other'] and max(x['siteRate'],x['observerRate'])<=.0005)
  rows.append(x)
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 print('worst energy',max(x['energy'] for x in rows))
 groups=collections.defaultdict(list)
 for x in rows:groups[x['stop'],x['scale'],x['eps'],x['noise'],x['h'],x['dt']].append(x)
 keys='identified accepted exact inferred readout timing retained homologous physical joint both adjusted'.split()
 for k,g in sorted(groups.items()):
  print(*k,len(g),'worst error',max((abs(x['bias']) for x in g if x['bias'] is not None),default=None),','.join(keys),*[sum(x[v] for x in g) for v in keys])

  if k[2:4]==(.006,1e-6):
   print('adjusted site and observer worst',*[max((x[j] for x in g if x[j]!=None),default=None) for j in ('siteRate','observerRate')],'passes with gap above .05',sum(x['adjusted'] and max(x['siteAdjusted'],x['observerAdjusted'])>.05 for x in g))
