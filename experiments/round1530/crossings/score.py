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
 for t in [.0005,.001,.002,.003,.004,.005]:
  baseline=np.median([crossing(y,t) for y in train])
  for j in range(4):
   y=g[8+j];n=crossing(y,t)
   for order in range(4):
    m=baseline if order==0 else crossing(pred[order-1,j],t)
    match=bool(np.isfinite(n)==np.isfinite(m))
    error=abs(m-n)*.5 if match and np.isfinite(n) else None
    slack=over=bound=None
    cert=False
    if np.isfinite(n):
     assert n>0
     slack=t-peak(y[:n]);over=abs(y[n])-t
     if order:
      bound=peak(y[:n+1]-pred[order-1,j,:n+1])
      cert=bound<min(slack,over)
      if cert:assert n==m
    rows.append(dict(zip(['h','dt','direction','eps'],k),threshold=t,angle=[22.5,202.5,112.5,292.5][j],order=order,time=finite(n*.5),predicted=finite(m*.5),match=match,error=error,slack=slack,over=over,bound=bound,cert=cert))
assert max(checks,default=0)<1e-10
print(len(frozen),'of 12 groups',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in frozen:
  for t in [.0005,.001,.002,.003,.004,.005]:
   sub=[r for r in rows if tuple(r[c] for c in ['h','dt','direction','eps'])==k and r['threshold']==t]
   for order in (range(4) if t==.001 else [3]):
    g=[r for r in sub if r['order']==order]
    err=[r['error'] for r in g if r['error'] is not None]
    print(*k,t,order,len(err),sum(not r['match'] for r in g),sum(r['cert'] for r in g),sum(x==0 for x in err),sum(x<=5 for x in err),med(err),max(err,default=None))
