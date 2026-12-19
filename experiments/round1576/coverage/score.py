from pathlib import Path
import numpy as np,hashlib,base64,json,csv
root=Path('../../round1533/offaxis')
targets=np.deg2rad([11.25,191.25,123.75,303.75])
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
  path=root/'forecasts'/('_'.join(map(str,k))+'.bin')
  assert path.with_suffix('.sha256').read_text()==hashlib.sha256(path.read_bytes()).hexdigest()+'  forecasts/'+path.name+'\n'
  pred=np.fromfile(path,dtype='<f8').reshape(4,4,30001)
  g={8+j:q[:,i]/q[0,i]-1}
  for t in (4800,7500,15000):
   r,=[x for x in archived if x['noise']==1e-6 and x['eps']==e and x['stop']==t]
   assert abs(r['drift']-abs(g[8+j][:2*t+1]).max())<1e-10
  ready=True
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
    finite=b<len(y)
    width=(b-a)*.5
    def fraction(mask):return float(weights[mask].sum())
    observed=fraction(ok)
    retained=fraction(keep)
    censored=fraction(keep&~ok)
    missing=fraction(ok&~finite)
    wide=fraction(ok&finite&~keep)
    assert abs(observed-missing-wide-retained+censored)<1e-10
    valid=ok&finite
    def quantile(q):
     if fraction(valid)==0:return None
     ids=np.argsort(width[valid])
     c=np.cumsum(weights[valid][ids])
     return float(width[valid][ids[np.searchsorted(c,q*c[-1])]])
    rows.append(dict(info,band=label,observed=observed,retained=retained,retainedCensored=censored,missing=missing,wide=wide,conditional=(retained-censored)/observed if observed else None,median=quantile(.5),p90=quantile(.9),missedLarge=fraction(keep&ok&(estimate<len(p))&(err>100))))
def key(r):return tuple(float(r[k]) for k in ['h','dt','direction','eps','angle','order'])+(r['band'],)
ref={key(r):r for r in csv.DictReader(open('../../round1575/crossing/summary.csv'))}
checked=[]
for r in rows:
 if key(r) not in ref:continue
 b=ref[key(r)]
 assert max(abs(r[k]-float(b[c])) for k,c in [('retained','coverage'),('retainedCensored','retainedCensored'),('missedLarge','missedLarge')])<1e-10
 assert abs(r['observed']+float(b['censored'])-1)<1e-10
 checked.append(r)
print(len(checked)//8,'of 24 angles')
if checked:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,checked[0]);w.writeheader();w.writerows(checked)
 for r in checked:
  if r['order']==3:print(*r.values())
