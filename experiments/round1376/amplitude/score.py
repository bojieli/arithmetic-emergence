from pathlib import Path
from jobs import schedule
import csv,collections,json,statistics,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set();digests=set();rows=[];checks=[];matched=0
methods=['endpoint','fit','smooth']
for f in sorted(Path('results').glob('*/*.out')):
 _,h,d,_,pct,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 assert data['sha256'] not in digests
 digests.add(data['sha256'])
 new=data['rows']
 assert len(new)==10
 for i,x in enumerate(new):
  assert (x['pulse'],x['noise'],x['h'],x['dt'],x['seed'])==([0,.005,-.005,.01,-.01][i//2],[1e-6,1e-5][i%2],h,d,seed)
 ref=Path('../../round1375/regression/results/1373')/f.parent.name/f.name
 if not ref.exists():continue
 old=json.loads(ref.read_text());matched+=1
 for noise in [1e-6,1e-5]:
  a,b=[{x['pulse']:x for x in g if x['noise']==noise} for g in (old,new)]
  assert a[0]['readout']==b[0]['readout']
  if a[0]['readout']:
   for method in methods:
    checks.extend(abs(u-v) for u,v in zip(a[0][method],b[0][method]))
  for sign in [1,-1]:
   target=a[sign*.02]
   for method in methods:
    r=dict(h=h,dt=d,beta=pct/100,sign=sign,noise=noise,method=method)
    for k,v,g in [(10,.002,a),(4,.005,b),(2,.01,b)]:
     error=None
     if target['readout'] and all(g[t]['readout'] for t in (0,v,-v)):
      errors=[]
      for j in range(2):
       z,p,m=[g[t][method][j] for t in (0,v,-v)]
       est=sign*k*(p-m)/2+k*k*((p-z)+(m-z))/2
       errors.append(abs(est-(target['clean'][j]-a[0]['clean'][j])))
      error=max(errors);assert math.isfinite(error)
     r['k'+str(k)]=error
    rows.append(r)
print(len(seen),'of 24 batches',matched,'matched targets')
print('control checks',len(checks),max(checks,default=None));assert max(checks,default=0)<1e-7
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for noise in [1e-6,1e-5]:
  for method in methods:
   g=[x for x in rows if x['noise']==noise and x['method']==method]
   shared=[r for r in g if all(r[k]!=None for k in ('k10','k4','k2'))]
   for k in ['k10','k4','k2']:
    print(noise,method,k,'pass, total, shared, median',sum(r[k]!=None and r[k]<.01 for r in g),len(g),len(shared),statistics.median(r[k] for r in shared) if shared else None)
 for x in rows:
  if x['beta']==.5 and x['method']=='fit' and x['noise']==1e-5:print(x)
