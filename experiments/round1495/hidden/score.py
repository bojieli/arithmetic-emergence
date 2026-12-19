from pathlib import Path
from jobs import schedule
import json,csv,math,statistics
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==24
def evaluate(tag,data,old):
 s,h,d,_,pct,seed=expected[tag]
 a=data['rows']
 assert len(a)==40
 checks=[]
 for x,y in zip(a[:24],old['rows'][:24],strict=True):
  for k,v in y.items():
   if k in ('perpOdd','perpEven'):continue
   if isinstance(v,float):checks.append(abs(x[k]-v))
   else:assert x[k]==v
 assert max(checks)<1e-7
 for j,x in enumerate(a):
  assert x['component']==['zero','full','full','reflected','reflected'][j//8]
  assert (x['scale'],x['h'],x['dt'],x['seed'],x['stop'],x['noise'],x['eps'])==(s,h,d,seed,[4800,7500,15000,30000][j%4],[1e-6,1e-5][j//4%2],[0,.006,-.006,.006,-.006][j//8])
  assert all(math.isfinite(v) for v in x.values() if isinstance(v,float))
  assert x['combined']==(x['joint'] and x['firstpass'] and x['energy']<=1e-5)
 u,v,w,z=[a[i] for i in (8,16,24,32)]
 de=max(abs(u['initial']-w['initial']),abs(v['initial']-z['initial']))
 dq=abs((u['charge0']-v['charge0'])-(w['charge0']-z['charge0']))/2
 signed=max(abs(u['charge0']-w['charge0']),abs(v['charge0']-z['charge0']))
 assert max(de,dq,signed)<1e-10
 m=data['metrics']
 result=[]
 for noise in (1e-6,1e-5):
  g=[x for x in a if x['noise']==noise and x['stop']==30000]
  assert len(g)==5
  b,c=[all(g[i]['combined'] for i in (0,j,j+1)) for j in (1,3)]
  result.append(dict(seed=seed,h=h,dt=d,noise=noise,full=b,reflected=c,same=b==c,stable=m['late'] is not None and m['late']<.5,energyError=de,signedChargeError=signed,oddChargeError=dq,evenChargeChange=((w['charge0']+z['charge0'])-(u['charge0']+v['charge0']))/2,fullOdd=g[0]['fullOdd'],reflectOdd=g[0]['reflectOdd'],**m))
 return checks,result
def main():
 seen=set();hashes=set();checks=[];rows=[];pairs=[]
 for f in sorted(Path('results').glob('*/*.out')):
  assert f.name not in seen
  seen.add(f.name)
  data=json.loads(f.read_text())
  assert data['sha256'] not in hashes
  hashes.add(data['sha256'])
  old,=Path('../../round1429/orthogonal/results').glob('*/'+f.name)
  test,group=evaluate(f.name,data,json.loads(old.read_text()))
  checks.extend(test);pairs.extend(group);rows.extend(data['rows'])
 print(len(seen),'of 24 batches, prefix checks',len(checks),max(checks,default=None))
 for name,table in [('paired',pairs),('summary',rows)]:
  if table:
   with open(name+'.csv','w') as f:
    w=csv.DictWriter(f,table[0]);w.writeheader();w.writerows(table)
 for key in sorted({(r['h'],r['dt'],r['noise']) for r in pairs}):
  g=[r for r in pairs if (r['h'],r['dt'],r['noise'])==key]
  print(*key,len(g),'stable same full reflected',*[sum(r[k] for r in g) for k in ['stable','same','full','reflected']],'median late',statistics.median(r['late'] if r['late'] is not None else float('inf') for r in g))
 for h,d in sorted({(r['h'],r['dt']) for r in pairs}):
  g=[r for r in pairs if r['h']==h and r['dt']==d and r['noise']==1e-6]
  print(h,d,'over .001, max late change, maximum rate change ppm',sum(r['lateMax']>.001 for r in g),max(r['lateMax'] for r in g),max(r['lateRatePPM'] for r in g))
 print('verified',len(pairs)//2)
if __name__=='__main__':main()
