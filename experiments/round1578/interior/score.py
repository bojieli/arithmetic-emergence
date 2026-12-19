from pathlib import Path
from jobs import schedule
import json,math,csv
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set();rows=[]
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 _,h,_,_,_,seed=expected[f.name]
 data=json.loads(f.read_text())
 assert len(data['rows'])==6 and len(data['sha256'])==64
 for i,r in enumerate(data['rows']):
  target=[.3125,.53125,.65625][i//2]
  assert (seed,h,i%2,target,.01)==(r['seed'],r['h'],r['unequal'],r['target'],r['eps'])
  t=r['truth']
  assert len(t)==125 and t==data['rows'][i%2]['truth']
  for mode in ['supplied','blind','joint']:
   a=r[mode];joint=mode=='joint'
   v=dict(h=h,seed=seed,target=target,unequal=i%2,mode=mode,energy=r['energy'],readable=r['readable'],accepted=a['accepted'],exact=a.get('exact',False),stage=a.get('stage'),stationary=a.get('stationary'),estimate=a.get('value') if joint else (target if mode=='supplied' else r['lam']),worst=None,passed=False)
   if a['accepted']:
    b=(a if joint else a['delayed'])['values']
    assert len(b)==125
    err=max(abs(math.sqrt(x/y)-1) for x,y in zip(b,t)) if min(b)>0 else None
    ok=bool(v['exact'] and ((max(b)-min(b)>.05)==bool(i%2)) and a['corr']>=.1 and err is not None and err<.01)
    v.update(worst=err,passed=ok and abs(v['estimate']-target)<.01)
    if joint:assert v['passed']==a['passed']
    else:assert ok==a['delayed']['passed']
   rows.append(v)
print(len(seen),'of 24 batches',len(rows),'checks')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for h,t,mode in sorted({(r['h'],r['target'],r['mode']) for r in rows}):
  g=[r for r in rows if (r['h'],r['target'],r['mode'])==(h,t,mode)]
  a,b=[{r['seed'] for r in g if r['unequal']==i and r['passed']} for i in [0,1]]
  print(h,t,mode,len(g)//2,len(a),len(b),'paired',sorted(a&b),'wrong',sum(r['accepted'] and not r['exact'] for r in g),'fallback',sum(bool(r['stage']) for r in g),'worst energy',max(r['energy'] for r in g))
