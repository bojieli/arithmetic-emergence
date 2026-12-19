from pathlib import Path
from collections import defaultdict
from jobs import schedule
import json,csv,math
expected={'_'.join(map(str,job))+'.out':job for rank,job in schedule()}
seen=set()
groups=defaultdict(list)
records=[]
for path in sorted(Path('results').glob('*/*.out')):
 assert path.name not in seen
 seen.add(path.name)
 _,h,_,_,_,seed=expected[path.name]
 data=json.loads(path.read_text())
 assert len(data['sha256'])==64 and len(data['rows'])==6
 for i,r in enumerate(data['rows']):
  e=[.003,.006,.01][i//2]
  assert (r['seed'],r['h'],r['eps'],r['unequal'])==(seed,h,e,i%2)
  for mode in ['supplied','blind']:
   a=r[mode]
   v=dict(seed=seed,h=h,eps=e,unequal=i%2,mode=mode,lam=1 if mode=='supplied' else r['lam'],readable=r['readable'],energy=r['energy'],accepted=a['accepted'],exact=a.get('exact',False),corr=a.get('corr'),gap=a.get('gap'))
   for k in ['ordinary','delayed']:
    v[k]=False
    v[k+'Error']=v[k+'Correct']=None
    if not a['accepted']:continue
    b=a[k]['values']
    assert len(b)==len(r['truth'])==125
    err=max(abs(math.sqrt(x/t)-1) for x,t in zip(b,r['truth'])) if min(b)>0 else None
    correct=(max(b)-min(b)>.05)==bool(i%2)
    v[k+'Error']=err
    v[k+'Correct']=correct
    v[k]=bool(v['exact'] and correct and err is not None and err<.01 and (k=='ordinary' or a['corr']>=.1))
    assert v[k]==a[k]['passed']
   records.append(v)
   groups[h,e,mode,i%2].append(v)
print(len(seen),'of 24 batches',len(records),'checks')
if records:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
for key,rows in sorted(groups.items()):
 def ids(field):return {r['seed'] for r in rows if r[field]}
 print(*key,len(rows),*(len(ids(k)) for k in ['readable','accepted','exact','ordinary','delayed']), 'lost',sorted(ids('ordinary')-ids('delayed')),'max_energy_drift',max(r['energy'] for r in rows))
 if key[-1]:
  shared={r['seed'] for r in groups[key[:-1]+(0,)] if r['delayed']}
  print('paired delayed passes',sorted(shared & ids('delayed')))
