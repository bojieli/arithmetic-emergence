from pathlib import Path
import numpy as np,csv,json,statistics,sys
base=Path('../../round1480/profile')
sys.path.insert(0,str(base))
from score import gains,decode,training,locations,measure
def mapping(y,loc,h,w,elapsed=False):
 c,b=[t[loc][0]+w*(t[loc][1]-t[loc][0]) for t in training]
 knots=b+(h*h-.25)*(c-b)/.75
 if np.diff(knots,axis=0).min()<=0:return None
 mid=np.arange(len(knots)) if elapsed else knots.mean(1)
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
def metrics(a,h,w,elapsed):
 if w is None:return None
 gap=late=individual=common=rate=0.
 for loc,y in a.items():
  if not np.isfinite(y).all():return None
  z=mapping(y,loc,h,w,elapsed)
  if z is None:return None
  err=z-.5*np.arange(len(z))[:,None]
  d=abs(z[:,0]-z[:,1]);c=abs(err.mean(1));m=abs(err).max(1)
  assert abs(c+d*.5-m).max()<1e-9
  gap=max(gap,float(d.max()))
  late=max(late,float(d[12021:].max()))
  individual=max(individual,float(m[12021:].max()))
  common=max(common,float(c[12021:].max()))
  r=(z[2400:]-z[:-2400])/1200-1
  rate=max(rate,float(abs(r).max()),float(abs(r[:,0]-r[:,1]).max()))
 return gap,late,individual,common,rate
def key(r):return int(r['run']),float(r['h']),int(r['code']),int(r['seed']),float(r['eps'])
refs={key(r):r for r in csv.DictReader(open('../../round1508/reference/summary.csv'))}
weights={key(r):r["weight"] for r in csv.DictReader(open("../../round1507/prefix/summary.csv"))}
previous={key(r):r for r in csv.DictReader(open('../../round1512/force/summary.csv'))}
rows=[];checks=[];seen=set()
for run,source in [(1434,Path('../../round1476/detector')),(1479,base)]:
 for f in sorted((source/'results'/str(run)).glob('*/*.out')):
  _,h,dt,_,code,seed=map(float,f.stem.split('_'))
  code=int(code) if run==1479 else -1
  seed=int(seed)
  group=run,h,code,seed
  if group+(.01,) not in refs:continue
  noisy=Path('results')/str(run)/f.parent.name/f.name
  early=Path('../../round1512/force')/noisy
  if not noisy.exists() or not early.exists() or group+(.01,) not in previous:continue
  graphpath=Path('../../round1514/sparse')/noisy
  if not graphpath.exists():continue
  graph={r['eps']:r for r in json.loads(graphpath.read_text()) if r['method']=='sparse'}
  prior=json.loads(early.with_suffix(".json").read_text())
  raw=np.fromfile(early,dtype='<f8').reshape(3,56385,2)
  meta=json.loads(noisy.with_suffix('.json').read_text())
  assert group not in seen
  seen.add(group)
  parent=Path('../../round1479/aperture' if run==1479 else '../../round1434/spatial')
  orig=json.loads((parent/'results'/f.parent.name/f.name).read_text())['rows']
  arr=decode(f,3)
  arr['observer']=np.fromfile(noisy,dtype='<f8').reshape(3,56385,2)*gains['observer'][:2]
  for i,e in enumerate([.003,.006,.01]):
   ref=refs[group+(e,)]
   x=orig[15+2*i]
   assert (x['h'],x['eps'],x['seed'])==(h,e,seed)
   m=meta[i]
   assert graph[e]['ok']==m['accepted'] and graph[e]['inferred']==m['inferred']
   if m['accepted']:assert m['exact']==graph[e]['exact']
   if prior[i]['exact'] and m['exact'] and np.isfinite(raw[i]).all():
    checks.append(abs(raw[i]*gains['observer'][:2]-arr['observer'][i]).max())
    assert abs(m['err']-prior[i]['err'])<1e-8
   def speed(B):return float(abs(np.sqrt(B/x['truthB'])-1)) if B and B>0 else None
   new=speed(m['B']);old=speed(x['B'])
   identified=bool(m['lam'] is not None and abs(m['lam']-1)<.01 and new is not None and new<.01)
   x=dict(x,readout=m['readout'],identified=identified)
   good=bool(x['identified'] and x['readout'] and x['retention']>=.5 and x['charge']<.001 and x['energy']<=1e-5 and x['core'])
   a={k:v[i] for k,v in arr.items()}
   obs=a['observer']
   end=np.searchsorted(obs.mean(1),6000,side='right')
   w=fit(obs[:end],h)
   row=dict(oldSpeed=old,newSpeed=new,lam=m["lam"],identified=identified,wrong=m["accepted"] and not m["exact"],prior=previous[group+(e,)]["prefixTimePass"]=="True",run=run,h=h,code=code,seed=seed,eps=e,weight=w,observed=x['readout'],other=good,low=ref['prefixTimeIndividual'],shift=abs(w-float(weights[group+(e,)])) if w is not None and weights[group+(e,)] else None)
   for tag,v in [('fixed',1),('prefix',w)]:
    for elapsed in [False,True]:
     z=metrics(a,h,v,elapsed)
     label=tag+('Time' if elapsed else 'Mid')
     for name,val in zip(['Gap','Late','Individual','Common','Rate'],z or [None]*5):
      row[label+name]=val
     row[label+'Pass']=bool(good and z and z[0]<=.05 and z[4]<=.0005)
   rows.append(row)
assert np.isfinite(checks).all() and max(checks,default=0)<1e-8
print(len(seen),'of 48 batches',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  writer=csv.DictWriter(f,rows[0]);writer.writeheader();writer.writerows(rows)
 for k in sorted(set(key(r)[:3]+(r['eps'],) for r in rows)):
  g=[r for r in rows if key(r)[:3]+(r['eps'],)==k]
  def med(col):
   a=[r[col] for r in g if r[col] is not None]
   return statistics.median(a) if a else None
  print(*k,len(g),sum(r['observed'] for r in g),sum(r['other'] for r in g),sum(r['wrong'] for r in g),sum(r['prior'] for r in g),sum(r['prefixTimePass'] for r in g),[r['seed'] for r in g if r['prior'] and not r['prefixTimePass']],*[med(c) for c in ['prefixTimeGap','prefixTimeRate','prefixTimeIndividual']])
