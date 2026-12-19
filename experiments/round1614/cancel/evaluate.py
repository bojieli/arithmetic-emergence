from pathlib import Path
import sys,csv,base64,json,hashlib,numpy as np
from jobs import schedule
sys.path.insert(0,'../../round1550/matched')
from matched import matched,gains
mapping=matched.__globals__['mapping']
src=Path('../../round1547/launch/evaluate.py').read_text()
exec(src[src.index('def estimate'):src.index('rows=[]')])
profiles=['control','plusPlus','minusMinus','plusMinus','minusPlus']
def evaluate(f,h,seed):
 data=json.loads(f.read_text())
 raw=base64.b64decode(data['ages'],validate=True)
 assert hashlib.sha256(raw).hexdigest()==data['check']
 ages=np.frombuffer(raw,dtype='<f8').reshape(5,112786,2)
 records=data['rows']
 control=records[0]
 _,fixed=estimate(control['gram'],control['B'],h)
 sites=[]
 rows=[]
 for name,y,r in zip(profiles,ages,records,strict=True):
  site=y[:56401]*gains['site'][:2]
  obs=y[56401:]
  if 'ageHash' in r:assert r['ageHash']==hashlib.sha256(obs.tobytes()).hexdigest()
  else:assert np.isnan(obs).all()
  same=bool(control['gram'] is not None and r['gram']==control['gram'])
  if control['group'] and r['group']:assert same
  own=estimate(r['gram'],r['B'],h)[1]
  physical=bool(r['core'] and r['retention']>=.5 and r['energy']<=1e-5 and r['charge']<.001)
  safe=bool(physical and r['exact'] and r['quality'] and r['speed']['ok'] and r['adjusted']<.05 and abs(r['value']-1)<.01 and abs(np.sqrt(r['B']*1.75**2/.95)-1)<.01)
  row=dict(checked=data["checked"],initialCharge=r["initialCharge"],initialInternal=r["initialInternal"],seed=seed,h=h,profile=name,launch=r['launch'],physical=physical,accepted=r['accepted'],wrong=r['accepted'] and not r['exact'],exact=r['exact'],speed=r.get('speed',{}).get('ok',False),safe=safe,group=r['group'],same=same,fixed=fixed,own=own)
  for tag,w in [('shared',fixed),('independent',own)]:
   z=matched(dict(site=site,observer=obs*r.get('factor',1)*gains['observer'][:2]),h,w,True)
   for label,v in zip(['Gap','Late','Individual','Common','Rate'],z or [None]*5):row[tag+label]=v
   row[tag]=bool(safe and z and z[0]<=.05 and z[-1]<=.0005)
  mapped=mapping(site,'site',h,fixed,True) if fixed is not None else None
  if name=='control':baseline=mapped
  row['change']=float(abs(mapped[12021:]-baseline[12021:]).max()) if mapped is not None and baseline is not None else None
  sites.append(mapped)
  rows.append(row)
 contrasts=[]
 for j,label in [(1,'same'),(3,'opposite')]:
  plus,minus=sites[j:j+2]
  m=dict(seed=seed,h=h,region=label,checked=data['checked'],rms=None,centered=None,common=None,relative=None,peak=None,finalCommon=None,finalRelative=None)
  if plus is not None and minus is not None:
   delta=(plus-minus)[12021:]
   def rms(v):return float(np.sqrt(np.mean(v*v)))
   common=delta.mean(1)
   relative=delta[:,0]-delta[:,1]
   m.update(rms=rms(delta),centered=rms(delta-delta.mean(0)),common=rms(common),relative=rms(relative),peak=float(abs(delta).max()),finalCommon=float(common[-1]),finalRelative=float(relative[-1]))
   assert abs(m['rms']**2-m['common']**2-.25*m['relative']**2)<1e-10
  contrasts.append(m)
 return rows,contrasts
def main():
 expected={'_'.join(map(str,job))+'.out':job for _,job in schedule()}
 rows=[];seen=set();pairs=[]
 for f in sorted(Path('results').glob('*/*.out')):
  assert f.name not in seen
  seen.add(f.name)
  _,h,_,_,_,seed=expected[f.name]
  group,pair=evaluate(f,h,seed)
  rows.extend(group);pairs.extend(pair)
 print(len(seen),'of 24 batches')
 if not rows:return
 print("verified controls",sum(r['checked'] for r in rows[::5]))
 with open('contrasts.csv','w') as f:
  w=csv.DictWriter(f,pairs[0]);w.writeheader();w.writerows(pairs)
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for h in sorted({r['h'] for r in rows}):
  group=[r for r in rows if r['h']==h]
  control={r['seed'] for r in group if r['profile']=='control' and r['shared']}
  for name in profiles:
   sub=[r for r in group if r['profile']==name]
   print(h,name,len(sub),*(sum(r[k] for r in sub) for k in ['physical','wrong','exact','speed','same','shared','independent']),'lost',sorted(control-{r['seed'] for r in sub if r['shared']}))
  group2=[r for r in pairs if r['h']==h]
  for metric in ['rms','centered','common','relative','peak']:
   valid=[(a[metric],b[metric]) for a,b in zip(group2[::2],group2[1::2]) if a[metric] is not None and b[metric] is not None]
   print(h,metric,'below quarter',sum(a<b/4 for a,b in valid),'valid',len(valid),'ratios',[(a['seed'],a[metric]/b[metric] if b[metric] else None) for a,b in zip(group2[::2],group2[1::2]) if a[metric] is not None],'other passes',sum(a['seed'] not in (4001,4007) and a[metric] is not None and b[metric] is not None and a[metric]<b[metric]/4 for a,b in zip(group2[::2],group2[1::2])))
if __name__=='__main__':main()
