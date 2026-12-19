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
def vectors(y,h):
 a,b=[mapping(y,'observer',h,w) for w in [0,1]]
 d=a[:,0]-a[:,1];s=b[:,0]-b[:,1]-d
 return d,s,y.mean(1)
def slope(d,s):return float(-(s@d)/(s@s))
def project(v,t):return t*((v@t)/(t@t))
def cut(y):return int(np.searchsorted(y.mean(1),6000,side='right'))
def remove(y,h):
 d,s,t=vectors(y,h)
 r=s-project(s,t)
 w=slope(d-project(d,t),r)
 assert abs(np.linalg.lstsq(np.column_stack([s,t]),-d,rcond=None)[0][0]-w)<1e-6
 return float(np.clip(w,-9/27,391/27)),float(r@r/(s@s))
root=Path('../../round1515/readings')
refs={key(r):r for r in csv.DictReader(open(root/'summary.csv'))}
low={key(r):r for r in csv.DictReader(open('../../round1507/prefix/summary.csv'))}
rows=[];checks=[];seen=set()
for run,source in [(1434,Path('../../round1476/detector')),(1479,base)]:
 for f in sorted((source/'results'/str(run)).glob('*/*.out')):
  _,h,dt,_,code,seed=map(float,f.stem.split('_'))
  code=int(code) if run==1479 else -1
  seed=int(seed);group=run,h,code,seed
  if group+(.01,) not in refs:continue
  assert group not in seen
  seen.add(group)
  arr=decode(f,3)
  raw=np.fromfile(root/'results'/str(run)/f.parent.name/f.name,dtype='<f8').reshape(3,56385,2)*gains['observer'][:2]
  for i,e in enumerate([.003,.006,.01]):
   r=refs[group+(e,)];l=low[group+(e,)]
   y=raw[i];z=arr['observer'][i];a=dict(site=arr['site'][i],observer=y)
   row=dict(run=run,h=h,code=code,seed=seed,eps=e,prior=r['prefixTimePass']=='True',passed=False,old=None,new=None,remaining=None,shift=None,pred=None,error=None,before=None,gap=None,individual=None,rate=None)
   rows.append(row)
   if not np.isfinite(y).all():continue
   end=cut(y);w=fit(y[:end],h)
   v,remain=remove(y[:end],h)
   checks.append(abs(w-float(r['weight'])))
   b=metrics(a,h,w,True);m=metrics(a,h,v,True)
   if b:
    checks.extend(abs(num-float(r['prefixTime'+name])) for num,name in zip(b,['Gap','Late','Individual','Common','Rate']))
   row.update(old=w,new=v,remaining=remain,before=b[0] if b else None)
   if m:row.update(gap=m[0],individual=m[2],rate=m[4],passed=r['other']=='True' and m[0]<=.05 and m[4]<=.0005)
   if not np.isfinite(z).all():continue
   checks.append(abs(fit(z[:cut(z)],h)-float(l['weight'])))
   n=min(cut(z),end)
   d,s,t=vectors(z[:n],h);p,q,_=vectors(y[:n],h)
   change=slope(p,q)-slope(d,s)
   pred=slope(project(p-d,t),s)
   row.update(shift=change,pred=pred,error=abs(pred-change))
assert max(checks,default=0)<1e-8
print(len(seen),'of 48 batches',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  writer=csv.DictWriter(f,rows[0]);writer.writeheader();writer.writerows(rows)
 for k in sorted(set(key(r)[:3]+(r['eps'],) for r in rows)):
  g=[r for r in rows if key(r)[:3]+(r['eps'],)==k]
  def med(col):
   a=[r[col] for r in g if r[col] is not None]
   return statistics.median(a) if a else None
  print(*k,len(g),sum(r['error'] is not None and r['error']<.5 for r in g),sum(r['prior'] for r in g),sum(r['passed'] for r in g),[r['seed'] for r in g if r['prior'] and not r['passed']],*[med(c) for c in ['remaining','error','before','gap','individual']])
