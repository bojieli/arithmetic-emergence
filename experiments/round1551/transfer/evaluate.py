from pathlib import Path
import sys,hashlib,csv,json,statistics,numpy as np
sys.path.insert(0,'../../round1550/matched')
from matched import gains,baseline,matched
source=Path('../../round1517/prospective')
table=Path('../../round1547/launch/summary.csv')
refs={(int(r['seed']),float(r['h']),float(r['eps'])):r for r in csv.DictReader(open(table)) if r['run']=='1516'}
rows=[];checks=[];seen=set()
for f in sorted(Path('results/1516').glob('*/*.out')):
 _,h,_,_,_,seed=map(float,f.stem.split('_'))
 seed=int(seed)
 if (seed,h,.012) not in refs:continue
 assert (seed,h) not in seen
 seen.add((seed,h))
 orig=source/f
 signals=np.fromfile(orig,dtype='<f8').reshape(4,112786,2)
 meta=json.loads(orig.with_suffix('.json').read_text())
 for e,y,m,r in zip([.002,.0045,.008,.012],signals,meta,json.loads(f.read_text()),strict=True):
  assert all(m[k]==r[k] for k in m)
  x=refs[seed,h,e]
  w=float(x['weight']) if x['weight'] else None
  site=y[:56401]*gains['site'][:2];obs=y[56401:]
  if 'factor' in r:assert r['ageHash']==hashlib.sha256(obs.tobytes()).hexdigest()
  else:assert np.isnan(obs).all()
  row=dict(h=h,seed=seed,eps=e,wrong=m['accepted'] and not m['exact'],observed=m['readout'],other=x['other']=='True',adjusted=r.get('adjusted'))
  for tag,factor,calc in [('old',1,baseline),('matched',r.get('factor',1),matched)]:
   z=calc(dict(site=site,observer=obs*factor*gains['observer'][:2]),h,w,True)
   row[tag+'Pass']=bool(row['other'] and z and (tag=='old' or r['adjusted']<.05) and z[0]<=.05 and z[-1]<=.0005)
   for field,val in zip(['gap','late','individual','common','rate'],z or [None]*5):
    row[tag+field]=val
    if tag=='old' and field in x:
     assert bool(x[field])==(val is not None)
     if val is not None:checks.append(abs(float(x[field])-val))
  assert row['oldPass']==(x['new']=='True')
  rows.append(row)
assert max(checks,default=0)<1e-8
print(len(seen),'of 24 batches',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  writer=csv.DictWriter(f,rows[0]);writer.writeheader();writer.writerows(rows)
 for h,e in sorted({(r['h'],r['eps']) for r in rows}):
  g=[r for r in rows if (r['h'],r['eps'])==(h,e)]
  p=[r for r in g if r['observed'] and r['adjusted']<.05 and r['oldgap'] is not None and r['matchedgap'] is not None]
  print(h,e,len(g),*[sum(r[k] for r in g) for k in ['wrong','observed','other','oldPass','matchedPass']],'lost',[r['seed'] for r in g if r['oldPass'] and not r['matchedPass']],'paired',len(p),*[statistics.median(r[t+'gap'] for r in p) if p else None for t in ['old','matched']])
