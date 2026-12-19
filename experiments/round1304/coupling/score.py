from jobs import schedule
from pathlib import Path
import json,csv,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set();rows=[];checks=[];control=[];hashes={}
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 s,h,d,profile,probe,seed=expected[f.name]
 data=json.loads(f.read_text())
 assert data['sha256'] not in hashes
 hashes[data['sha256']]=f
 a=data['rows']
 assert [x['lam'] for x in a]==[0,.25,.5,.75,1]
 for x in a:
  assert all(math.isfinite(v) for v in x.values())
  x.update(h=h,dt=d,profile=profile,probe=probe,seed=seed)
  rows.append(x)
 name='_'.join(map(str,(s,h,d,0,1,seed)))+'.out'
 root=Path('../../round1301/equilibrium' if profile else '../../round1297/directional')
 ref=root/f.parent/name
 if ref.exists():
  b=[x for x in json.loads(ref.read_text())['rows'] if x['eps']==.01*probe]
  checks.append(abs(min(x['retention'] for x in b)-a[-1]['retention']))
  if not probe:
   if profile:control.append(abs(b[0]['pair']-a[-1]['pair']))
   else:
    r=Path('../../round1301/equilibrium/baseline')/f.parent.name/name
    if r.exists():control.append(abs(json.loads(r.read_text())[0][2]-a[-1]['pair']))
print(len(seen),'of',len(expected),'batches, retention checks',len(checks),max(checks,default=None),'control pair checks',len(control),max(control,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 Path('raw.sha256').write_text(''.join(f'{k}  {v.parent.name}/{v.stem}.raw\n' for k,v in hashes.items()))
 print('energy flags',sum(r['energy']>1e-5 for r in rows),'max',max(r['energy'] for r in rows))
 for key in sorted(set((r['profile'],r['probe'],r['h'],r['dt']) for r in rows)):
  a=[r for r in rows if (r['profile'],r['probe'],r['h'],r['dt'])==key]
  groups=[a[i:i+5] for i in range(0,len(a),5)]
  print(key,len(groups),'lower at zero',sum(g[0]['pair']<g[-1]['pair'] for g in groups),'monotone increasing',sum(all(r['pair']<=s['pair'] for r,s in zip(g,g[1:])) for g in groups))
  for j in range(5):
   b=a[j::5]
   print(j/4,'worst pair ppm',max(r['pair'] for r in b)*1e6,'pass pair,individual,retention,charge,readable',sum(r['pair']<=.0005 for r in b),sum(max(r['ordinary'],r['central'])<=.0005 for r in b),sum(r['retention']>=.5 for r in b),sum(r['charge']<.001 for r in b),sum(r['readable'] for r in b))
