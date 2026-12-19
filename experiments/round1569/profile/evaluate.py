from pathlib import Path
import sys,csv,base64,json,hashlib,numpy as np
from jobs import schedule
sys.path.insert(0,'../../round1550/matched')
from matched import matched,gains
mapping=matched.__globals__['mapping']
src=Path('../../round1547/launch/evaluate.py').read_text()
exec(src[src.index('def estimate'):src.index('rows=[]')])
profiles=['control','innerPlus','innerMinus','outerPlus','outerMinus']
def evaluate(f,h,seed):
 data=json.loads(f.read_text())
 raw=base64.b64decode(data['ages'],validate=True)
 assert hashlib.sha256(raw).hexdigest()==data['check']
 ages=np.frombuffer(raw,dtype='<f8').reshape(5,112786,2)
 records=data['rows']
 control=records[0]
 _,fixed=estimate(control['gram'],control['B'],h)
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
  row=dict(seed=seed,h=h,profile=name,launch=r['launch'],physical=physical,accepted=r['accepted'],wrong=r['accepted'] and not r['exact'],exact=r['exact'],speed=r.get('speed',{}).get('ok',False),safe=safe,group=r['group'],same=same,fixed=fixed,own=own)
  for tag,w in [('shared',fixed),('independent',own)]:
   z=matched(dict(site=site,observer=obs*r.get('factor',1)*gains['observer'][:2]),h,w,True)
   for label,v in zip(['Gap','Late','Individual','Common','Rate'],z or [None]*5):row[tag+label]=v
   row[tag]=bool(safe and z and z[0]<=.05 and z[-1]<=.0005)
  mapped=mapping(site,'site',h,fixed,True) if fixed is not None else None
  if name=='control':baseline=mapped
  row['change']=float(abs(mapped[12021:]-baseline[12021:]).max()) if mapped is not None and baseline is not None else None
  rows.append(row)
 return rows
def main():
 expected={'_'.join(map(str,job))+'.out':job for _,job in schedule()}
 rows=[];seen=set()
 for f in sorted(Path('results').glob('*/*.out')):
  assert f.name not in seen
  seen.add(f.name)
  _,h,_,_,_,seed=expected[f.name]
  rows.extend(evaluate(f,h,seed))
 print(len(seen),'of 24 batches')
 if not rows:return
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for h in sorted({r['h'] for r in rows}):
  group=[r for r in rows if r['h']==h]
  control={r['seed'] for r in group if r['profile']=='control' and r['shared']}
  for name in profiles:
   sub=[r for r in group if r['profile']==name]
   print(h,name,len(sub),*(sum(r[k] for r in sub) for k in ['physical','wrong','exact','speed','same','shared','independent']),'lost',sorted(control-{r['seed'] for r in sub if r['shared']}))
  for seed in sorted({r['seed'] for r in group}):
   changes=[r['change'] for r in group if r['seed']==seed]
   print(h,seed,changes,'outer larger',None not in changes and max(changes[3:])>max(changes[1:3]))
if __name__=='__main__':main()
