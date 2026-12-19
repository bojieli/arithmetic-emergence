from pathlib import Path
import csv,hashlib,sys,json,numpy as np
sys.path.insert(0,'../../round1550/matched')
from matched import gains,decode,baseline,matched
def table(path):
 f=Path('../../round'+path+'/summary.csv')
 return list(csv.DictReader(open(f))) if f.exists() else []
def key(r):return int(r['seed']),float(r['h']),float(r['eps'])
launch={key(r):r for r in table('1547/launch')}
transfer={key(r):r for r in table('1554/transfer')}
speeds={key(r):r for r in table('1563/instrument') if r['method']=='new'}
rows=[];seen=set();checks=[]
for f in sorted(Path('results').glob('*/*/*.out')):
 run=int(f.parts[1])
 _,h,_,_,_,seed=map(float,f.stem.split('_'))
 seed=int(seed)
 first=run==1434
 amps=[.003,.006,.01] if first else [.002,.0045,.008,.012]
 if any((seed,h,e) not in launch or (seed,h,e) not in (speeds if first else transfer) for e in amps):continue
 assert (seed,h) not in seen
 seen.add((seed,h))
 orig=Path('../../round1515/readings' if first else '../../round1517/prospective')/f
 raw=json.loads((Path('../../round1434/spatial' if first else '../../round1516/transfer')/'results'/f.parent.name/f.name).read_text())['rows']
 rdata=json.loads(f.read_text())[int(first):]
 meta=json.loads(orig.with_suffix('.json').read_text())
 if first:
  site=decode(Path('../../round1476/detector')/f,3)['site']
  obs=np.fromfile(orig,dtype='<f8').reshape(3,56385,2)
 else:
  y=np.fromfile(orig,dtype='<f8').reshape(4,112786,2)
  site=y[:,:56401]*gains['site'][:2];obs=y[:,56401:]
 for i,(e,m,r,s,o) in enumerate(zip(amps,meta,rdata,site,obs,strict=True)):
  k=seed,h,e
  x=raw[13+2*(i+int(first))]
  assert x['eps']==e and x['noise']==1e-5
  assert all(r[c]==m[c] for c in m)
  if 'factor' in r:assert hashlib.sha256(o.tobytes()).hexdigest()==r['ageHash']
  else:assert np.isnan(o).all()
  v=launch[k]
  w=float(v['weight']) if v['weight'] else None
  old=baseline(dict(site=s,observer=o*gains['observer'][:2]),h,w,True)
  new=matched(dict(site=s,observer=o*r.get('factor',1)*gains['observer'][:2]),h,w,True)
  if old:checks.extend(abs(float(v[c])-old[j]) for c,j in [('gap',0),('individual',2),('rate',4)])
  else:assert not v['gap']
  def timed(z):return bool(z and z[0]<=.05 and z[-1]<=.0005)
  assert (v['new']=='True')==bool(v['other']=='True' and timed(old))
  safe=bool(r['accepted'] and r['exact'] and r['quality'] and abs(r['value']-1)<.01 and abs(np.sqrt(r['B']/x['truthB'])-1)<.01 and x['core'] and x['retention']>=.5 and x['energy']<=1e-5 and x['charge']<.001)
  speed=r['exact'] and r['speed']['ok']
  good=safe and r['adjusted']<.05
  prior=good and r['inferred'] and timed(new)
  if first:assert speed==(speeds[k]['passed']=='True')
  else:assert prior==(transfer[k]['new']=='True')
  rows.append(dict(run=run,seed=seed,h=h,eps=e,exact=r['exact'],wrong=r['accepted'] and not r['exact'],originalSpeed=r['inferred'],speed=speed,safe=safe,adjusted=good,timing=timed(new),prior=prior,standard=safe and speed and timed(old),passed=good and speed and timed(new),gap=new[0] if new else None,rate=new[-1] if new else None,err=r['err'],calibrated=r.get('adjusted')))
assert max(checks,default=0)<1e-8
print(len(seen),'of 48 batches',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  writer=csv.DictWriter(f,rows[0]);writer.writeheader();writer.writerows(rows)
 for key0 in sorted({(r['run'],r['h'],r['eps']) for r in rows}):
  g=[r for r in rows if (r['run'],r['h'],r['eps'])==key0]
  print(*key0,len(g),*[sum(r[c] for r in g) for c in ['wrong','exact','originalSpeed','speed','safe','adjusted','timing','prior','standard','passed']],'lost',[r['seed'] for r in g if r['prior'] and not r['passed']])
