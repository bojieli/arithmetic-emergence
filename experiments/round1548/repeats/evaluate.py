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
def estimate(gram,B,h):
 if gram is None or not B or B<=0:return None,None
 shape=.0512*np.exp(-(10+h*np.arange(-1,2))**2*.95/(800*B))
 norm=shape@shape
 if norm<=0:return None,None
 p=max(0.,shape@gram@shape/(100*norm**2)-1e-10/(3*norm))
 return float(np.sqrt(p)),float(np.clip((p-9e-6)/27e-6,-9/27,391/27))
base19=Path('../../round1519/repeats')
refs={(int(r['seed']),float(r['eps']),int(r['rep'])):r for r in csv.DictReader(open(base19/'summary.csv'))}
checks=[]
rows=[];seen=set()
for f in sorted(Path('results').glob('*/*/*.out')):
 rep=int(f.parts[1])
 name=Path(f.parent.name)/f.name
 old=json.loads((Path('../../round1434/spatial/results')/name).read_text())['rows']
 site=decode(Path('../../round1476/detector/results/1434')/name,3)['site']
 launch=json.loads(f.read_text())
 f=base19/f
 meta=json.loads(f.with_suffix('.json').read_text())
 obs=np.fromfile(f,dtype='<f8').reshape(2,56385,2)*gains['observer'][:2]
 for i,y,m in zip([2,4],obs,meta,strict=True):
  x=old[11+2*i];h=x['h'];seed=x['seed'];e=x['eps']
  assert h==2/3 and 3301<=seed<=3308 and e in [.003,.01] and 1<=rep<=4
  k=(seed,e,rep)
  assert k not in seen
  seen.add(k)
  identified=bool(m['lam'] is not None and abs(m['lam']-1)<.01 and m['B'] is not None and m['B']>0 and abs(np.sqrt(m['B']/x['truthB'])-1)<.01)
  good=bool(identified and m['readout'] and x['retention']>=.5 and x['charge']<.001 and x['energy']<=1e-5 and x['core'])
  a=dict(site=site[i-2],observer=y)
  row=dict(seed=seed,eps=e,rep=rep,wrong=m['accepted'] and not m['exact'],graph=m['inferred'],readout=m['readout'],other=good)
  prefix=y[:cut(y)]
  w=fit(prefix,h)
  v=remove(prefix,h)[0] if w is not None else None
  z0=launch[(i-2)//2]
  assert z0['eps']==e
  for field in ['lam','B']:checks.append(abs(z0[field]-m[field]))
  amp,lw=estimate(z0['gram'],m['B'],h)
  row.update(amplitude=amp,exact=z0['exact'])
  for tag,weight in [('fixed',1),('prefix',w),('adjust',v),('launch',lw)]:
   z=metrics(a,h,weight,True)
   row[tag+'Weight']=weight
   for name2,val in zip(['Gap','Late','Individual','Common','Rate'],z or [None]*5):
    row[tag+name2]=val
   row[tag+'Pass']=bool(good and z and z[0]<=.05 and z[4]<=.0005)
  for field,val in refs[k].items():
   if val in ['True','False']:assert str(row[field])==val
   elif val:checks.append(abs(row[field]-float(val)))
   else:assert row[field] is None
  rows.append(row)
assert len(rows)==64 and max(checks)<1e-8
print('checks',len(checks),max(checks),'exact groups',sum(r['exact'] for r in rows))
print(len(rows),'of 64 observations')
if rows:
 with open('summary.csv','w') as f:
  writer=csv.DictWriter(f,rows[0]);writer.writeheader();writer.writerows(rows)
 details=[]
 for e in [.003,.01]:
  g=[r for r in rows if r['eps']==e]
  for s in range(3301,3309):
   valid=[r for r in g if r['seed']==s and r['readout'] and r['prefixIndividual'] is not None and r['adjustIndividual'] is not None and r['launchIndividual'] is not None]
   d=dict(seed=s,eps=e,n=len(valid))
   for tag in ['fixed','prefix','adjust','launch']:
    d[tag+'SD']=statistics.stdev(r[tag+'Weight'] for r in valid) if len(valid)==4 else None
    d[tag+'Error']=statistics.median(r[tag+'Individual'] for r in valid) if len(valid)>=3 else None
   details.append(d)
  print(e,len(g),*[sum(r[k] for r in g) for k in ('wrong','graph','readout','other','fixedPass','prefixPass','adjustPass','launchPass')])
  for metric in ['SD','Error']:
   paired=[d for d in details if d['eps']==e and d['prefix'+metric] is not None]
   print(metric,len(paired),sum(d['adjust'+metric]>d['launch'+metric] for d in paired),*[statistics.median(d[tag+metric] for d in paired) if paired else None for tag in ['fixed','prefix','adjust','launch']])
  for change in ['lost','gained']:
   print(change,[(r['seed'],r['rep']) for r in g if r['adjustPass']!=r['launchPass'] and r['adjustPass']==(change=='lost')])
 with open('directions.csv','w') as f:
  writer=csv.DictWriter(f,details[0]);writer.writeheader();writer.writerows(details)
