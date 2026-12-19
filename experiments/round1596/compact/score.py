from pathlib import Path
from jobs import schedule
import csv,json
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set();rows=[]
for p in sorted(Path('results').glob('*/*.out')):
 _,h,d,_,_,seed=expected[p.name]
 assert p.name not in seen
 seen.add(p.name)
 data=json.loads(p.read_text())
 tag=p.stem.split('_')
 tag[1]='1' if h==.5 else '0.5'
 prev=Path('../../round1560/heldout/results')/p.parent.name/('_'.join(tag)+'.out')
 assert json.loads(prev.read_text())['sha256']==data['reference']
 check=max(data['control'].values())
 for lam,r in zip([.65625,.75,.875,.9375,1.],data['rows'],strict=True):
  assert lam==r['lam'] and r['scaled']<=r['retention']+1e-10
  valid=r['core'] and r['retention']>=.5 and r['energy']<=1e-5 and r['charge']<.001
  violation=r['bound'] is not None and r['bound']>500
  assert violation==(r['first'] is not None)
  rows.append(dict(seed=seed,h=h,dt=d,control=check,valid=valid,violation=violation,joint=valid and violation and check<1e-8,**r))
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for key in sorted({(r['h'],r['dt'],r['lam']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'],r['lam'])==key]
  print(key,len(g),'max control',max(r['control'] for r in g),'min retention',min(r['retention'] for r in g),'core, detector, valid, violation, joint',*[sum(r[k] for r in g) for k in ['core','far','valid','violation','joint']])
