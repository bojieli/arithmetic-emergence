from pathlib import Path
import numpy as np,json,base64,hashlib,csv
def peak(x):return float(np.max(abs(x)))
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

read(Path('../../round1493/harmonics/results'),'1494','midpoints')
assert max(checks,default=0)<1e-10
root=Path('../../round1533/offaxis')
targets=np.deg2rad([11.25,191.25,123.75,303.75])
angles=np.deg2rad([0,180,90,270,45,225,135,315,22.5,202.5,112.5,292.5])
def design(a,n):return np.column_stack([np.ones(len(a))]+[f(a*j) for j in range(1,n+1) for f in (np.cos,np.sin)])
def fit(y,n):
 X=design(angles,n)
 assert np.linalg.matrix_rank(X)==2*n+1 and np.linalg.cond(X)<10
 b=np.linalg.pinv(X)@y
 assert abs(X.T@(X@b-y)).max()<1e-11
 return design(targets,n)@b
paths={}
for k,g in sorted(groups.items()):
 if len(g)!=12:continue
 y=np.stack([g[j] for j in range(12)])
 path=folder/('_'.join(map(str,k))+'.bin')
 seal=path.with_suffix('.json')
 if not seal.exists():
  assert not path.exists()
  present=sorted(f.name for f in (root/'results').glob('*/*.out'))
  data=np.stack([fit(y,n) for n in (4,5)]).astype('<f8').tobytes()
  with path.open('xb') as f:f.write(data)
  with seal.open('x') as f:json.dump(dict(sha256=hashlib.sha256(data).hexdigest(),training=hashlib.sha256(y.tobytes()).hexdigest(),present=present),f)
 meta=json.loads(seal.read_text())
 assert hashlib.sha256(path.read_bytes()).hexdigest()==meta['sha256'] and hashlib.sha256(y.tobytes()).hexdigest()==meta['training']
 paths[k]=(path,meta)
print(len(paths),'of 12 forecasts',len(checks),'checks')
def clock(u):
 i=np.searchsorted(u,.001)
 return .5*i if i<len(u) else None
seen=set();rows=[];central_rows=[]
for f in sorted((root/'results').glob('*/*.out')):
 _,h,d,idx,_,_=map(float,f.stem.split('_'))
 assert f.name not in seen
 seen.add(f.name)
 j=int(idx)%4
 angle=float(np.rad2deg(targets[j]).round(2))
 archived=json.loads((Path('../../round1534/offaxis/results')/f.parent.name/f.name).read_text())['rows']
 q=np.frombuffer(base64.b64decode(json.loads(f.read_text()),validate=True),dtype='<f8').reshape(30001,2)
 for i,e in enumerate([0,.006]):
  k=(h,d,int(idx)//4,e)
  if k not in paths:continue
  path,meta=paths[k]
  pred=np.fromfile(path,dtype='<f8').reshape(2,4,30001)
  prior=f.name in meta['present']
  g={8+j:q[:,i]/q[0,i]-1}
  for t in (4800,7500,15000):
   r,=[x for x in archived if x['noise']==1e-6 and x['eps']==e and x['stop']==t]
   assert abs(r['drift']-abs(g[8+j][:2*t+1]).max())<1e-10
  ready=True
  for order in [5]:
   info=dict(zip(['h','dt','direction','eps'],k),angle=angle,order=order,prior=prior)
   radius=np.maximum.accumulate(abs(pred[1,j]-pred[0,j]))
   magnitude=abs(pred[1,j])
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


def key(r):return tuple(float(r[k]) for k in ['h','dt','direction','eps','angle'])+(r['band'],)
ref={key(r):r for r in csv.DictReader(open('../../round1575/crossing/summary.csv')) if r['order']=='3'}
paired=[]
for r in rows:
 if key(r) not in ref:continue
 b=ref[key(r)]
 r.update(oldMean=float(b['average']),oldCoverage=float(b['coverage']))
 r.update(better=r['average']<r['oldMean'] and r['coverage']>r['oldCoverage'])
 paired.append(r)
print(len(paired)//4,'of 24 angles')
for name,group in [('central',central_rows),('summary',paired)]:
 if group:
  with open(name+'.csv','w') as f:
   w=csv.DictWriter(f,group[0]);w.writeheader();w.writerows(group)
for r in paired:print(*(r[k] for k in ['h','dt','direction','eps','angle','band','prior','oldMean','average','oldCoverage','coverage','retainedCensored','missedLarge','maximum']))
