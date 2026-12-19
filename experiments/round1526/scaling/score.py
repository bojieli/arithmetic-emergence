from pathlib import Path
from jobs import schedule
import json,csv,math,statistics
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==48
def evaluate(tag,data,old):
 s,h,d,_,pct,seed,amp=expected[tag]
 a=data['rows']
 assert len(a)==40
 checks=[]
 for x,y in zip(a[:8],old['rows'][:8],strict=True):
  for k,v in y.items():
   if k in ('fullOdd','fullEven','reflectOdd','reflectEven'):continue
   if isinstance(v,float):checks.append(abs(x[k]-v))
   else:assert x[k]==v
 assert max(checks)<1e-7
 for j,x in enumerate(a):
  assert x['component']==['zero','full','full','reflected','reflected'][j//8]
  assert (x['scale'],x['h'],x['dt'],x['seed'],x['stop'],x['noise'],x['eps'])==(s,h,d,seed,[4800,7500,15000,30000][j%4],[1e-6,1e-5][j//4%2],[0,amp,-amp,amp,-amp][j//8])
  assert all(math.isfinite(v) for v in x.values() if isinstance(v,float))
  assert x['combined']==(x['joint'] and x['firstpass'] and x['energy']<=1e-5)
 u,v,w,z=[a[i] for i in (8,16,24,32)]
 de=max(abs(u['initial']-w['initial']),abs(v['initial']-z['initial']))
 dq=abs((u['charge0']-v['charge0'])-(w['charge0']-z['charge0']))/2
 assert max(de,dq)<1e-10
 m=data['metrics']
 result=[]
 for noise in (1e-6,1e-5):
  g=[x for x in a if x['noise']==noise and x['stop']==30000]
  assert len(g)==5
  b,c=[all(g[i]['combined'] for i in (0,j,j+1)) for j in (1,3)]
  result.append(dict(amp=amp,seed=seed,h=h,dt=d,noise=noise,full=b,reflected=c,same=b==c,stable=m['late'] is not None and m['late']<.5,energyError=de,oddChargeError=dq,evenChargeChange=((w['charge0']+z['charge0'])-(u['charge0']+v['charge0']))/2,fullOdd=g[0]['fullOdd'],reflectOdd=g[0]['reflectOdd'],**m))
 return checks,result
def main():
 seen=set();hashes=set();checks=[];rows=[];pairs=[]
 for f in sorted(Path('results').glob('*/*.out')):
  assert f.name not in seen
  seen.add(f.name)
  data=json.loads(f.read_text())
  assert data['sha256'] not in hashes
  hashes.add(data['sha256'])
  original='_'.join(f.stem.split('_')[:-1])+'.out'
  old=json.loads((Path('../../round1466/reflection/results')/f.parent.name/original).read_text())
  assert data['reference']==old['sha256']
  test,group=evaluate(f.name,data,old)
  checks.extend(test);pairs.extend(group)
  amp=expected[f.name][-1]
  rows.extend(dict(amp=amp,**r) for r in data['rows'])
  record(f,data,original)
 print(len(seen),'of 48 batches, prefix checks',len(checks),max(checks,default=None))
 for name,table in [('paired',pairs),('summary',rows)]:
  if table:
   with open(name+'.csv','w') as f:
    w=csv.DictWriter(f,table[0]);w.writeheader();w.writerows(table)
 for key in sorted({(r['h'],r['dt'],r['noise'],r['amp']) for r in pairs}):
  g=[r for r in pairs if (r['h'],r['dt'],r['noise'],r['amp'])==key]
  print(*key,len(g),'full reflected',sum(r['full'] for r in g),sum(r['reflected'] for r in g))
 scaling()
 print('verified',len(pairs)//2)
import numpy as np,base64
signals={}
def record(f,data,original):
 _,h,d,_,_,seed,amp=expected[f.name]
 raw=np.frombuffer(base64.b64decode(data['change'],validate=True),dtype='<f8')
 assert raw.shape==(30001,) and abs(abs(raw).max()-data['metrics']['lateMax'])<1e-9
 x=np.array(data['projection'])*(.006/amp)
 signals[h,d,seed,amp]=(x,raw)
 parent=Path('../../round1524/shared/results/1466')/f.parent.name/original
 if parent.exists():
  old=np.fromfile(parent,dtype='<f8')
  assert old.shape==raw.shape
  signals[h,d,seed,.006]=(x,old)
def rms(y):return float(np.sqrt(np.mean(y*y)))
def ratio(a,b):return a/b if b>0 else None
def scaling():
 rows=[]
 for h,d in sorted(set(k[:2] for k in signals)):
  seeds=[s for s in range(3201,3209) if all((h,d,s,v) in signals for v in [.006,.003,.0015])]
  if not seeds:continue
  X=np.array([signals[h,d,s,.003][0] for s in seeds])
  for j,s in enumerate(seeds):
   A,B,C=[signals[h,d,s,v][1] for v in [.006,.003,.0015]]
   assert abs(X[j]-signals[h,d,s,.0015][0]).max()<1e-12
   a,b=rms(A-2*B),rms(B-2*C)
   c=rms(A-10*B+16*C)
   r=dict(h=h,dt=d,seed=s,strong=rms(A),linear=a,weak=b,cubic=c,ratio=ratio(a,b),improved=c<a,fit6=None,fit3=None,fit15=None,first=None,second=None)
   if len(seeds)==8:
    ix=np.arange(8)!=j
    for v,k in zip([.006,.003,.0015],['fit6','fit3','fit15']):
     Y=np.array([signals[h,d,t,v][1] for t in seeds])
     coef,_,rank,_=np.linalg.lstsq(X[ix],Y[ix],rcond=None)
     assert rank==2
     r[k]=rms(Y[j]-X[j]@coef)
    r.update(first=ratio(r['fit6'],r['fit3']),second=ratio(r['fit3'],r['fit15']))
   rows.append(r)
   if s==3204:print('3204',r)
  group=[r for r in rows if (r['h'],r['dt'])==(h,d)]
  print('scaling',h,d,len(group),sum(r['ratio'] is not None and 5<=r['ratio']<=12 for r in group),sum(r['improved'] for r in group),*[statistics.median(r[k] for r in group) if all(r[k]!=None for r in group) else None for k in ('first','second')])
 if rows:
  with open('scaling.csv','w') as f:
   w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 print(len(rows),'of 24 matched triples')
if __name__=='__main__':main()
