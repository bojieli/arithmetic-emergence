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
    large=(err>100)&ok&(estimate<len(p))
    rows.append(dict(info,average=area,band=label,central=bool(central),coverage=fraction(keep),unbracketed=fraction((actual<a)|(actual>b)),censored=fraction(~ok),retainedCensored=fraction(keep&~ok),large=fraction(large),missedLarge=fraction(keep&large),missed=fraction(keep&ok&(err>5)),maximum=err[keep&ok].max() if (keep&ok).any() else None))

print(len(seen),'of 24 angles')
for name,group in [('central',central_rows),('summary',rows)]:
 if group:
  with open(name+'.csv','w') as f:
   w=csv.DictWriter(f,group[0]);w.writeheader();w.writerows(group)
for r in central_rows:print(*(r[k] for k in ['h','dt','direction','angle','eps','order','keep','predicted','actual']))
for r in rows:print(r['eps'],r['order'],r['band'],r['average'],r['coverage'],r['retainedCensored'],r['missedLarge'],r['maximum'])
