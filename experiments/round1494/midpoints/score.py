from jobs import schedule
from pathlib import Path
import csv,json,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
rows=[];seen=set();checks=[];hashes={}
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,angle,_,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 digest=data['sha256']
 assert digest not in hashes
 hashes[digest]=f
 a=data['rows']
 assert len(a)==30
 for j,x in enumerate(a):
  assert (x['scale'],x['h'],x['dt'],x['seed'],x['stop'],x['noise'],x['eps'])==(s,h,d,seed,[4800,7500,15000][j%3],[1e-6,1e-5][j//3%2],[0,.001,.003,.006,.01][j//6])
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert not x['joint'] or x['scaled_joint']
  x['direction']=angle//4
  x['phase']=['22.5','202.5','112.5','292.5'][angle%4]
  rows.append(x)
print(len(seen),'of 24 batches, prefix checks',len(checks),max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 Path('raw.sha256').write_text(''.join(f'{k}  {v.parent.name}/{v.stem}.raw\n' for k,v in hashes.items()))
 print('worst endpoint energy error',max(x['energy'] for x in rows))
 groups={}
 for x in rows:groups.setdefault(tuple(x[k] for k in ['direction','phase','h','dt','eps','noise','stop']),[]).append(x)
 for key,g in sorted(groups.items()):
  print(*key,len(g),'min fractions',min(x['retention'] for x in g),min(x['scaled'] for x in g),'infer,readout,timing,physical,fixed joint,scaled joint,firstpass,combined',*[sum(x[k] for x in g) for k in ('inferred','readout','timing','physical','joint','scaled_joint','firstpass','combined')])
 assert max(checks,default=0)<1e-7
paired={}
for x in rows:
 if x['stop']==15000 and x['noise']==1e-6 and x['eps'] in (0,.006):
  paired.setdefault((x['h'],x['dt'],x['eps'],x['direction']),{})[x['phase']]=x['drift']
for k,g in sorted(paired.items()):
 if len(g)==4:
  dx=g['22.5']-g['202.5'];dy=g['112.5']-g['292.5']
  print('opposite signed differences in peak drift',k,dx,dy,'max',max(abs(dx),abs(dy)))
