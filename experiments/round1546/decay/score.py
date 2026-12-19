from pathlib import Path
import numpy as np,hashlib,base64,json,csv
rows=[];checks=[];complete=0
training={}
angles0=np.deg2rad([0,180,90,270,45,225,135,315])
for run0,offset in [(1369,0),(1451,4)]:
 for f0 in sorted(Path('../../round1450/interference/results',str(run0)).glob('*/*.out')):
  _,h,d,i,_,_=map(float,f0.stem.split('_'))
  q=np.frombuffer(base64.b64decode(json.loads(f0.read_text()),validate=True),dtype='<f8').reshape(30001,2)
  for col,e in enumerate([0,.006]):
   training.setdefault((h,d,int(i)//4,e),{})[int(i)%4+offset]=q[:,col]/q[0,col]-1
def envelope(k):
 y=np.stack([training[k][j] for j in range(8)])
 def amplitude(order):
  c,s=[(fun(order*angles0)[:,None]*y).sum(axis=0)/4 for fun in (np.cos,np.sin)]
  return np.maximum.accumulate(np.hypot(c,s))
 a,b=amplitude(2),amplitude(3)
 c=np.maximum.accumulate(abs((np.cos(4*angles0)[:,None]*y).mean(axis=0)))
 tail=np.divide(b*b,a-b,out=np.zeros_like(b),where=a>b)
 return a>b,np.maximum(c,tail),y
def key(r):return float(r['h']),float(r['dt']),int(r['direction']),float(r['eps']),float(r['angle']),r['band']
for run,src,ref,angles in [(1494,'1493/harmonics','1532/warning',[22.5,202.5,112.5,292.5]),(1534,'1533/offaxis','1533/offaxis',[11.25,191.25,123.75,303.75])]:
 root=Path('../../round'+src)
 f=Path('../../round'+ref)/'summary.csv'
 if not f.exists():continue
 refs={key(r):r for r in csv.DictReader(open(f)) if r.get('order','3')=='3'}
 groups={}
 for path in sorted((root/'results').glob('*/*.out')):
  _,h,d,i,_,_=map(float,path.stem.split('_'))
  q=np.frombuffer(base64.b64decode(json.loads(path.read_text()),validate=True),dtype='<f8').reshape(30001,2)
  for col,e in enumerate([0,.006]):
   g=groups.setdefault((h,d,int(i)//4,e),{})
   assert int(i)%4 not in g
   g[int(i)%4]=np.maximum.accumulate(abs(q[:,col]/q[0,col]-1))
 for k,g in sorted(groups.items()):
  if len(g)!=4 or not all(k+(a,b) in refs for a in angles for b in ['broad','near']):continue
  path=Path('forecasts')/('_'.join(map(str,k))+'.bin')
  blob=(root/path).read_bytes()
  assert hashlib.sha256(blob).hexdigest()+'  '+str(path)+'\n'==(root/path.with_suffix('.sha256')).read_text()
  pred=np.frombuffer(blob,dtype='<f8').reshape(-1,4,30001)
  valid,tail,train=envelope(k)
  import importlib.util
  spec=importlib.util.spec_from_file_location('sealed',root/'model.py')
  model=importlib.util.module_from_spec(spec);spec.loader.exec_module(model)
  assert model.forecast(train).tobytes()==blob
  complete+=1
  for j,angle in enumerate(angles):
   r=np.maximum.accumulate(abs(pred[2,j]-pred[1,j]))
   m=abs(pred[2,j])
   baseline=[m+r,m,np.maximum(m-r,0)]
   r=np.maximum.accumulate(np.where(valid,tail,r))
   series=[np.maximum.accumulate(t) for t in (m+r,m,np.maximum(m-r,0))]+[g[j]]
   for band,lo,hi in [('broad',.0005,.005),('near',.0009,.0011)]:
    old=[np.maximum.accumulate(x) for x in baseline]
    edges=np.unique(np.r_[lo,hi,*[np.clip(u,lo,hi) for u in series+old]])
    weights=np.diff(edges)/(hi-lo)
    new=[np.searchsorted(u,edges[1:]) for u in series]
    t=new[-1]
    a,p,b=[np.searchsorted(u,edges[1:]) for u in old]
    n=len(m)
    assert (a<=p).all() and (p<=b).all()
    keep=(b<n)&(b-a<=10)
    timed=(b<n)&(np.maximum(p-a,b-p)<=10)
    absent=a==n
    wide=(b<n)&~timed
    openend=(a<n)&(b==n)
    assert (timed|~keep).all() and (timed.astype(int)+absent+wide+openend==1).all()
    bad=(t<n)&(abs(t-p)>10)
    def frac(x):return float(weights[x].sum())
    prev=refs[k+(angle,band)]
    for label,mask in [('coverage',keep),('censored',t==n),('unbracketed',(t<a)|(t>b)),('missed',keep&bad),('retainedCensored',keep&(t==n))]:
     checks.append(abs(frac(mask)-float(prev[label])))
    before=timed
    a,p,b,t=new
    assert (a<=p).all() and (p<=b).all()
    timed=(b<n)&(np.maximum(p-a,b-p)<=10)
    absent=a==n
    wide=(b<n)&~timed
    openend=(a<n)&(b==n)
    rows.append(dict(zip(['h','dt','direction','eps'],k),run=run,angle=angle,band=band,original=frac(before),outside=frac((t<a)|(t>b)),large=frac(timed&(t<n)&(abs(t-p)>200)),timed=frac(timed),absent=frac(absent),wide=frac(wide),open=frac(openend),miss=frac(timed&bad),addedMiss=frac(timed&~before&bad),missCensored=frac(timed&(t==n)),falseAbsent=frac(absent&(t<n)),maxError=float(abs(t-p)[timed&(t<n)].max()/2) if (timed&(t<n)).any() else None))
assert max(checks,default=0)<1e-10
print(complete,'of 24 groups',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for run in [1494,1534]:
  for band in ['broad','near']:
   a=[r for r in rows if r['run']==run and r['band']==band]
   if a:print(run,band,len(a),*[min(r[c] for r in a) for c in ['original','timed']],*[max(r[c] or 0 for r in a) for c in ['outside','large','miss','addedMiss','missCensored','falseAbsent','maxError']])
 for r in rows:
  if r['original']<=.5:print(*r.values())
