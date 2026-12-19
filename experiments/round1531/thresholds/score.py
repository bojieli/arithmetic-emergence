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
 for j,angle in enumerate([22.5,202.5,112.5,292.5]):
  y=np.maximum.accumulate(abs(g[8+j]))
  for order in (1,2,3):
   p=np.maximum.accumulate(abs(pred[order-1,j]))
   for u,field in [(y,'time'),(p,'predicted')]:
    n=int(np.searchsorted(u,.001))
    ref=known[angle,order][field]
    assert (n==len(u) and not ref) or (n<len(u) and n*.5==float(ref))
   for label,lo,hi in [('broad',.0005,.005),('near',.0009,.0011)]:
    a,b=np.clip(y,lo,hi),np.clip(p,lo,hi)
    edges=np.unique(np.r_[lo,a,b,hi])
    weights=np.diff(edges)/(hi-lo)
    i1,i2=[np.searchsorted(u,edges[1:]) for u in (y,p)]
    error=.5*abs(i1-i2)
    area=.5*abs(a-b).sum()/(hi-lo)
    assert abs(area-error@weights)<1e-8
    valid=(i1<len(y))&(i2<len(p))
    mismatch=(i1<len(y))^(i2<len(p))
    imax=int(np.argmax(np.where(valid,error,-1)))
    def fraction(mask):return float(weights[mask].sum())
    rows.append(dict(zip(['h','dt','direction','eps'],k),angle=angle,order=order,band=label,exact=fraction(valid&(error==0)),within=fraction(valid&(error<=5)),large=fraction(valid&(error>100)),mismatch=fraction(mismatch),covered=fraction(valid),average=area,maxError=error[imax] if valid.any() else None,lower=edges[imax] if valid.any() else None,upper=edges[imax+1] if valid.any() else None))
assert max(checks,default=0)<1e-10
print(len(frozen),'of 12 groups',len(rows),'curves')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in frozen:
  for label in ('broad','near'):
   for order in (1,2,3):
    g=[r for r in rows if tuple(r[c] for c in ['h','dt','direction','eps'])==k and r['order']==order and r['band']==label]
    print(*k,label,order,*[round(v,8) for v in (min(r['exact'] for r in g),min(r['within'] for r in g),max(r['large'] for r in g),max(r['mismatch'] for r in g),np.mean([r['average'] for r in g]),max((r['maxError'] or 0) for r in g))])
