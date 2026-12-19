from pathlib import Path
import numpy as np,json,base64,hashlib,csv
from model import forecast,peak,targets
training=Path('../../round1450/interference/results')
groups={};checks=[];rows=[];frozen=[]
folder=Path('forecasts');folder.mkdir(exist_ok=True)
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
paths={}
for k,g in sorted(groups.items()):
 if len(g)!=8:continue
 blob=forecast(np.stack([g[j] for j in range(8)])).tobytes()
 path=folder/('_'.join(map(str,k))+'.bin')
 digest=hashlib.sha256(blob).hexdigest()
 seal=path.with_suffix('.sha256')
 line=digest+'  '+str(path)+'\n'
 if not path.exists():
  assert not seal.exists()
  with path.open('xb') as f:f.write(blob)
  with seal.open('x') as f:f.write(line)
 assert path.read_bytes()==blob and seal.read_text()==line
 frozen.append(line);paths[k]=path
Path('predictions.sha256').write_text(''.join(frozen))

read(Path('results'),'1494','midpoints')
assert max(checks,default=0)<1e-10
central_rows=[]
complete=0
def clock(u):
 i=np.searchsorted(u,.001)
 return .5*i if i<len(u) else None
for k,path in paths.items():
 pred=np.fromfile(path,dtype='<f8').reshape(4,4,30001)
 g=groups[k]
 ready=len(g)==12
 complete+=ready
 for j,angle in enumerate(np.rad2deg(targets).round(2)):
  for order in [3,4]:
   info=dict(zip(['h','dt','direction','eps'],k),angle=angle,order=order)
   radius=np.maximum.accumulate(abs(pred[2,j]-pred[1,j]))
   magnitude=abs(pred[order-1,j])
   upper=np.maximum.accumulate(magnitude+radius)
   lower=np.maximum.accumulate(np.maximum(0,magnitude-radius))
   p=np.maximum.accumulate(magnitude)
   def enter(t):
    early,late=[np.searchsorted(u,t) for u in (upper,lower)]
    return early,late,(late<len(p))&((late-early)<=10)
   central=bool(enter(.001)[2])
   if ready:y=np.maximum.accumulate(abs(g[8+j]))
   central_rows.append(dict(info,early=clock(upper),late=clock(lower),keep=central,predicted=clock(p),ready=ready,actual=clock(y) if ready else None))
   if not ready:continue
   for label,lo,hi in [('broad',.0005,.005),('near',.0009,.0011)]:
    edges=np.unique(np.r_[lo,hi,*[np.clip(u,lo,hi) for u in (p,y,upper,lower)]])
    weights=np.diff(edges)/(hi-lo)
    a,b,keep=enter(edges[1:])
    actual,estimate=[np.searchsorted(u,edges[1:]) for u in (y,p)]
    assert (a<=estimate).all() and (estimate<=b).all()
    err=abs(actual-estimate)*.5
    area=.5*abs(np.clip(y,lo,hi)-np.clip(p,lo,hi)).sum()/(hi-lo)
    assert abs(err@weights-area)<1e-8
    def fraction(mask):return float(weights[mask].sum())
    ok=actual<len(y)
    large=(err>100)&ok&(estimate<len(p))
    rows.append(dict(info,average=area,band=label,central=bool(central),coverage=fraction(keep),unbracketed=fraction((actual<a)|(actual>b)),censored=fraction(~ok),retainedCensored=fraction(keep&~ok),large=fraction(large),missedLarge=fraction(keep&large),missed=fraction(keep&ok&(err>5)),maximum=err[keep&ok].max() if (keep&ok).any() else None))

print(len(frozen),'forecasts sealed',complete,'of 12 groups scored',len(checks),'prefix checks',max(checks,default=0))
for name,data in [('central',central_rows),('summary',rows)]:
 if data:
  with open(name+'.csv','w') as f:
   w=csv.DictWriter(f,data[0]);w.writeheader();w.writerows(data)
for order in [3,4]:
 print(order,'central retained',sum(r['keep'] for r in central_rows if r['order']==order),'of',len(central_rows)//2)
 for band in ['broad','near']:
  sub=[r for r in rows if r['order']==order and r['band']==band]
  if sub:print(band,'min coverage',min(r['coverage'] for r in sub),'worst retained censoring, misses >100, misses >5, maximum',*[max(r[c] or 0 for r in sub) for c in ['retainedCensored','missedLarge','missed','maximum']])
