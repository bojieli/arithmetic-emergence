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
  for order in [3]:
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
   local=abs(pred[2,j]-pred[1,j])
   high=np.maximum.accumulate(magnitude+local)
   low=np.maximum.accumulate(np.maximum(0,magnitude-local))
   flat=np.diff(p)==0
   counts=np.r_[0,np.cumsum(flat)]
   # A run over five time units requires eleven consecutive flat steps.
   starts=np.flatnonzero(counts[11:]-counts[:-11]==11)
   for label,lo,hi in [('broad',.0005,.005),('near',.0009,.0011)]:
    edges=np.unique(np.r_[lo,hi,*[np.clip(u,lo,hi) for u in (p,y,upper,lower,high,low)]])
    weights=np.diff(edges)/(hi-lo)
    a,b,keep=enter(edges[1:])
    actual,estimate,left,right=[np.searchsorted(u,edges[1:]) for u in (y,p,high,low)]
    assert np.all((a<=left)&(left<=estimate)&(estimate<=right)&(right<=b))
    localKeep=(right<len(p))&((right-left)<=10)
    assert not np.any(keep&~localKeep)
    new=localKeep&~keep
    ok=actual<len(p)
    err=abs(actual-estimate)*.5
    def frac(mask):return float(weights[mask].sum())
    wide=ok&(b<len(p))&~keep
    A,B=a[wide],b[wide]
    w=weights[wide]
    wait=counts[B]-counts[A]
    assert np.all((wait>=0)&(wait<=B-A))
    long=np.searchsorted(starts,B-11,side='right')>np.searchsorted(starts,A)
    total=float(w@(B-A))
    rows.append(dict(info,band=label,wide=frac(wide),flatShare=float(w@wait)/total if total else None,shortWithoutFlats=float(w[(B-A-wait)<=10].sum()),longFlat=float(w[long].sum()/w.sum()) if len(w) else None,original=frac(keep),instant=frac(localKeep),new=frac(new),newOver5=frac(new&ok&(err>5)),newOver100=frac(new&ok&(err>100)),newCensored=frac(new&~ok),outside=frac(ok&((actual<left)|(actual>right))),originalOutside=frac(ok&((actual<a)|(actual>b))),maxNew=float(err[new&ok].max()) if (new&ok).any() else None))
def key(r):return tuple(float(r[k]) for k in ['h','dt','direction','eps','angle','order'])+(r['band'],)
ref={key(r):r for r in csv.DictReader(open('../../round1576/coverage/summary.csv'))}
checked=[]
for r in rows:
 if key(r) not in ref:continue
 b=ref[key(r)]
 assert abs(r['original']-float(b['retained']))<1e-10 and abs(r['wide']-float(b['wide']))<1e-10
 checked.append(r)
print(len(checked)//4,'of 24 angles')
if checked:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,checked[0]);w.writeheader();w.writerows(checked)
 for r in checked:print(*r.values())
