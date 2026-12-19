from pathlib import Path
import runpy,json,csv,numpy as np,statistics
api=runpy.run_path('../../round1517/prospective/score.py')
gains,decode,metrics,fit=[api[n] for n in ['gains','decode','metrics','fit']]
def estimate(gram,B,h):
 if gram is None or not B or B<=0:return None,None
 shape=.0512*np.exp(-(10+h*np.arange(-1,2))**2*.95/(800*B))
 norm=shape@shape
 if norm<=0:return None,None
 p=max(0.,shape@gram@shape/(100*norm**2)-1e-10/(3*norm))
 return float(np.sqrt(p)),float(np.clip((p-9e-6)/27e-6,-9/27,391/27))
rows=[];seen=set();checks=[]
for run,root in [(1434,Path('../../round1515/readings')),(1516,Path('../../round1517/prospective'))]:
 if not (root/'summary.csv').exists():continue
 refs={(float(r['h']),int(r['seed']),float(r['eps'])):r for r in csv.DictReader(open(root/'summary.csv')) if int(r.get('run',run))==run}
 for f in sorted((Path('results')/str(run)).glob('*/*.out')):
  _,h,_,_,_,seed=map(float,f.stem.split('_'))
  seed=int(seed)
  inputs=json.loads(f.read_text())
  if run==1434:inputs=inputs[1:]
  if any((h,seed,x['eps']) not in refs for x in inputs):continue
  key=run,h,seed
  assert key not in seen
  seen.add(key)
  p=root/f
  meta=json.loads(p.with_suffix('.json').read_text())
  if run==1434:
   arr=decode(Path('../../round1476/detector')/f,3)
   arr['observer']=np.fromfile(p,dtype='<f8').reshape(3,56385,2)*gains['observer'][:2]
  else:
   y=np.fromfile(p,dtype='<f8').reshape(4,112786,2)
   arr=dict(site=y[:,:56401]*gains['site'][:2],observer=y[:,56401:]*gains['observer'][:2])
  for i,(x,m) in enumerate(zip(inputs,meta,strict=True)):
   e=x['eps'];r=refs[h,seed,e]
   amplitude,w=estimate(x['gram'],m['B'],h)
   a={k:v[i] for k,v in arr.items()}
   obs=a['observer']
   v=fit(obs[:np.searchsorted(obs.mean(1),6000,side='right')],h)
   old=metrics(a,h,v,True);new=metrics(a,h,w,True)
   for field,val in zip(['weight']+['prefixTime'+q for q in ['Gap','Late','Individual','Common','Rate']],[v]+list(old or [None]*5)):
    assert bool(r[field])==(val is not None)
    if val is not None:checks.append(abs(float(r[field])-val))
   def passed(t):return bool(r['other']=='True' and t and t[0]<=.05 and t[-1]<=.0005)
   assert passed(old)==(r['prefixTimePass']=='True')
   rows.append(dict(run=run,h=h,seed=seed,eps=e,exact=x['exact'],wrong=x['gram'] is not None and not x['exact'],amplitude=amplitude,weight=w,fit=v,old=passed(old),new=passed(new),other=r['other']=='True',observed=r['observed']=='True',prior=old[2] if old else None,individual=new[2] if new else None,gap=new[0] if new else None,rate=new[-1] if new else None))
assert max(checks,default=0)<1e-8
print(len(seen),'of 48 batches',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  writer=csv.DictWriter(f,rows[0]);writer.writeheader();writer.writerows(rows)
 for k in sorted({(r['run'],r['h'],r['eps']) for r in rows}):
  g=[r for r in rows if (r['run'],r['h'],r['eps'])==k]
  paired=[r for r in g if r['observed'] and r['prior'] is not None and r['individual'] is not None]
  print(*k,len(g),*[sum(r[c] for r in g) for c in ['exact','wrong','old','new']],'lost',[r['seed'] for r in g if r['old'] and not r['new']],'paired',len(paired),sum(r['individual']<r['prior'] for r in paired),*[statistics.median(r[c] for r in paired) if paired else None for c in ['prior','individual']])
