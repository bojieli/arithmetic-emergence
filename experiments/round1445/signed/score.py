import csv,base64,json,struct,itertools
from pathlib import Path
files=sorted(Path('results').glob('*/*/*.out'))
arms={};errors=[]
stops=[4800,7500,15000]
for p in files:
 src=p.parts[-3]
 ref=Path('../../round'+src)/('partition' if src=='1364' else 'factors')/'results'/p.parent.name/p.name
 rows=json.loads(ref.read_text())['rows']
 _,h,d,_,pct,_=map(float,p.stem.split('_'))
 arm=('base' if pct==100 else 'both') if src=='1364' else ('central' if pct<100 else 'ordinary')
 raw=base64.b64decode(json.loads(p.read_text()),validate=True)
 assert len(raw)==30001*16
 for i,series in enumerate(zip(*struct.iter_unpack('<dd',raw))):
  eps=i*.006
  y=[x-series[0] for x in series]
  for t in stops:
   r,=[r for r in rows if r['eps']==eps and r['noise']==1e-6 and r['stop']==t]
   errors.extend([abs(series[0]-r['charge0']),abs(max(map(abs,y[:2*t+1]))-r['drift']*abs(r['charge0']))])
  for b in ([50,60,70,80] if arm=='base' else [int(pct)%100]):
   g=arms.setdefault((h,d,b,eps),{})
   assert arm not in g
   g[arm]=y
assert max(errors,default=0)<1e-12
print(len(files),'of 48 batches',len(errors),'checks',max(errors,default=0))
out=[]
for (h,d,b,e),g in sorted(arms.items()):
 if len(g)!=4:continue
 for t in stops:
  a,o,c,z=[g[k][:2*t+1] for k in ('base','ordinary','central','both')]
  y=[x-u-v+w for x,u,v,w in zip(z,o,c,a)]
  def peak(x):return max(map(abs,x))
  def mean(x):return (sum(x[-2400:-1])+.5*(x[-2401]+x[-1]))/2400
  j=max(range(len(o)),key=lambda k:abs(o[k]))
  k=max(range(len(y)),key=lambda k:abs(y[k]))
  r=dict(h=h,dt=d,pct=b,eps=e,stop=t,peak=peak(y),signed=y[k],time=k/2,peaks=peak(z)-peak(o)-peak(c)+peak(a),mean=mean(y),ordinary=mean(o),atOrdinary=y[j],ordinaryTime=j/2,ratio=abs(mean(y))/peak(y),passed=abs(mean(y))>.5*peak(y) and mean(y)*mean(o)<0)
  assert abs(mean(y)-(mean(z)-mean(o)-mean(c)+mean(a)))<1e-12
  out.append(r)
  if t==15000:print(*r.values())
if out:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,out[0]);w.writeheader();w.writerows(out)
if len(files)==48:assert len(out)==72
