from pathlib import Path
import numpy as np,json,base64,hashlib,csv
import sys
root=Path('../../round1493/harmonics')
sys.path.insert(0,str(root))
from model import forecast,metrics,peak
training=Path('../../round1450/interference/results')
groups={};checks=[];rows=[];frozen=[]
def read(root,run,sub):
 for f in sorted(root.glob('*/*.out')):
  _,h,d,angle,_,_=map(float,f.stem.split('_'))
  ref=Path('../../round'+run)/sub/'results'/f.parent.name/f.name
  a=json.loads(ref.read_text())['rows']
  q=np.frombuffer(base64.b64decode(json.loads(f.read_text()),validate=True),dtype='<f8').reshape(30001,2)
  for i,e in enumerate((0,.006)):
   y=q[:,i]/q[0,i]-1
   for t in [4800,7500,15000]:
    r,=[r for r in a if r['eps']==e and r['noise']==1e-6 and r['stop']==t]
    checks.append(abs(r['drift']-peak(y[:2*t+1])))
   g=groups.setdefault((h,d,int(angle)//4,e),{})
   j=int(angle)%4+{'1369':0,'1451':4,'1494':8}[run]
   assert j not in g
   g[j]=y
for run,sub in [('1369','seeded'),('1451','diagonal')]:read(training/run,run,sub)
assert max(checks,default=0)<1e-10
read(root/'results','1494','midpoints')
def crossing(y,t):
 hits=np.flatnonzero(abs(y)>=t)
 return int(hits[0]) if len(hits) else np.inf
def finite(v):return float(v) if np.isfinite(v) else None
def med(x):return float(np.median(x)) if x else None
for k,g in sorted(groups.items()):
 if len(g)!=12:continue
 train=np.stack([g[j] for j in range(8)])
 path=Path('forecasts')/('_'.join(map(str,k))+'.bin')
 blob=(root/path).read_bytes()
 assert hashlib.sha256(blob).hexdigest()+'  '+str(path)+'\n'==(root/path.with_suffix('.sha256')).read_text()
 assert forecast(train).tobytes()==blob
 pred=np.frombuffer(blob,dtype='<f8').reshape(3,4,30001)
 frozen.append(k)
 known={(float(r['angle']),int(r['order'])):r for r in csv.DictReader(open('../../round1530/crossings/summary.csv')) if float(r['threshold'])==.001 and (float(r['h']),float(r['dt']),int(r['direction']),float(r['eps']))==k}
 if len(known)!=16:
  frozen.pop();continue
 previous={(float(r['angle']),r['band']):r for r in csv.DictReader(open('../../round1531/thresholds/summary.csv')) if int(r['order'])==3 and (float(r['h']),float(r['dt']),int(r['direction']),float(r['eps']))==k}
 if len(previous)!=8:
  frozen.pop();continue
 for j,angle in enumerate([22.5,202.5,112.5,292.5]):
  radius=np.maximum.accumulate(abs(pred[2,j]-pred[1,j]))
  magnitude=abs(pred[2,j])
  upper=np.maximum.accumulate(magnitude+radius)
  lower=np.maximum.accumulate(np.maximum(0,magnitude-radius))
  p=np.maximum.accumulate(magnitude)
  y=np.maximum.accumulate(abs(g[8+j]))
  assert (upper>=p).all() and (lower<=p).all()
  def enter(t):
   early,late=[np.searchsorted(u,t) for u in (upper,lower)]
   return early,late,(late<len(p))&((late-early)<=10)
  _,_,central=enter(.001)
  for label,lo,hi in [('broad',.0005,.005),('near',.0009,.0011)]:
   edges=np.unique(np.r_[lo,hi,*[np.clip(u,lo,hi) for u in (p,y,upper,lower)]])
   weights=np.diff(edges)/(hi-lo)
   a,b,keep=enter(edges[1:])
   actual,estimate=[np.searchsorted(u,edges[1:]) for u in (y,p)]
   assert (a<=estimate).all() and (estimate<=b).all()
   err=abs(actual-estimate)*.5
   checks.append(abs(err@weights-float(previous[angle,label]['average'])))
   def fraction(mask):return float(weights[mask].sum())
   ok=actual<len(y)
   large=(err>100)&ok&(estimate<len(p))
   rows.append(dict(zip(['h','dt','direction','eps'],k),angle=angle,band=label,central=bool(central),coverage=fraction(keep),unbracketed=fraction((actual<a)|(actual>b)),censored=fraction(~ok),retainedCensored=fraction(keep&~ok),large=fraction(large),missedLarge=fraction(keep&large),missed=fraction(keep&ok&(err>5)),maximum=err[keep&ok].max() if (keep&ok).any() else None))
assert max(checks,default=0)<1e-8
print(len(frozen),'of 12 groups',len(rows),'curves',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in frozen:
  for label in ['broad','near']:
   sub=[r for r in rows if tuple(r[c] for c in ['h','dt','direction','eps'])==k and r['band']==label]
   print(*k,label,sum(r['central'] for r in sub),min(r['coverage'] for r in sub),*[max(r[c] or 0 for r in sub) for c in ['unbracketed','retainedCensored','missedLarge','missed','maximum']])
