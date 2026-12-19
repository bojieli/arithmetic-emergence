from pathlib import Path
import numpy as np,csv,json,statistics,sys
base=Path('../../round1480/profile')
sys.path.insert(0,str(base))
from score import decode,training,locations,measure
def mapping(y,loc,h,w):
 c,b=[t[loc][0]+w*(t[loc][1]-t[loc][0]) for t in training]
 knots=b+(h*h-.25)*(c-b)/.75
 if np.diff(knots,axis=0).min()<=0:return None
 mid=knots.mean(1)
 z=np.empty_like(y)
 for j in range(2):
  q=knots[:,j];v=y[:,j]
  i=np.clip(np.searchsorted(q,v)-1,0,len(q)-2)
  z[:,j]=mid[i]+(v-q[i])*(mid[i+1]-mid[i])/(q[i+1]-q[i])
 if np.diff(z,axis=0).min()<=0:return None
 return z
def fit(y,h):
 if not np.isfinite(y).all() or len(y)<2:return None
 a,b=[mapping(y,'observer',h,w) for w in [0,1]]
 if a is None or b is None:return None
 d=a[:,0]-a[:,1];s=b[:,0]-b[:,1]-d
 if s@s<1e-18:return None
 return float(np.clip(-(s@d)/(s@s),-9/27,391/27))
def metrics(a,h,w):
 if w is None:return (None,)*3
 full=late=rate=0.
 for loc,y in a.items():
  if not np.isfinite(y).all():return (None,)*3
  z=mapping(y,loc,h,w)
  if z is None:return (None,)*3
  gap=abs(z[:,0]-z[:,1])
  full=max(full,float(gap.max()))
  late=max(late,float(gap[12021:].max()))
  r=(z[2400:]-z[:-2400])/1200-1
  rate=max(rate,float(abs(r).max()),float(abs(r[:,0]-r[:,1]).max()))
 return full,late,rate
rows=[];checks=[];seen=set()
for run,source,table in [(1434,Path('../../round1476/detector'),Path('../../round1478/scaled')),(1479,base,Path('../../round1496/gradient'))]:
 if not (table/'summary.csv').exists():continue
 refs={(int(r['seed']),float(r['h']),int(r.get('code',-1)),float(r['eps'])):r for r in csv.DictReader(open(table/'summary.csv'))}
 for f in sorted((source/'results'/str(run)).glob('*/*.out')):
  _,h,dt,_,code,seed=map(float,f.stem.split('_'))
  code=int(code) if run==1479 else -1
  seed=int(seed)
  if (seed,h,code,.01) not in refs:continue
  group=run,h,code,seed
  assert group not in seen
  seen.add(group)
  parent=Path('../../round1479/aperture' if run==1479 else '../../round1434/spatial')
  orig=json.loads((parent/'results'/f.parent.name/f.name).read_text())['rows']
  arr=decode(f,3)
  for i,e in enumerate([.003,.006,.01]):
   ref=refs[seed,h,code,e]
   x=orig[14+2*i]
   assert (x['h'],x['eps'],x['seed'])==(h,e,seed)
   good=bool(x['identified'] and x['readout'] and x['retention']>=.5 and x['charge']<.001 and x['energy']<=1e-5 and x['core'])
   a={k:v[i] for k,v in arr.items()}
   obs=a['observer']
   end=np.searchsorted(obs.mean(1),6000,side='right')
   w=fit(obs[:end],h)
   amp=ref['amplitude' if run==1479 else 'estimate']
   row=dict(run=run,h=h,code=code,seed=seed,eps=e,weight=w,estimate=np.sqrt(max(0,9+27*w))*.001 if w is not None else None,cut=end)
   for tag,v in [('fixed',1),('blind',(float(amp)**2-9e-6)/27e-6 if amp else None),('prefix',w)]:
    full,late,rate=metrics(a,h,v)
    if tag!='prefix':
     for label,t in [('Gap',full),('Rate',rate)]:
      value=ref[tag+label]
      assert bool(value)==(t is not None)
      if value:checks.append(abs(float(value)-t))
    row.update({tag+'Gap':full,tag+'Late':late,tag+'Rate':rate,tag+'Pass':bool(good and full is not None and full<=.05 and rate<=.0005)})
   rows.append(row)
assert max(checks,default=0)<1e-8
print(len(seen),'of 48 batches',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  writer=csv.DictWriter(f,rows[0]);writer.writeheader();writer.writerows(rows)
 def key(r):return r['run'],r['h'],r['code'],r['eps']
 for k in sorted(set(map(key,rows))):
  g=[r for r in rows if key(r)==k]
  def med(col):
   a=[r[col] for r in g if r[col] is not None]
   return statistics.median(a) if a else None
  print(*k,len(g),sum(r['prefixLate'] is not None and r['prefixLate']<r['fixedLate'] for r in g),sum(r['prefixPass'] for r in g),*[med(c) for c in ['fixedLate','blindLate','prefixLate','estimate']])
