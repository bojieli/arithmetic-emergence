from jobs import schedule
from pathlib import Path
import csv,json,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
rows=[];seen=set();checks=[];hashes={}
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,_,pct,seed=expected[f.name]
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
  x['beta']=(pct%100)/100
  x['arm']='ordinary' if pct>100 else 'central'
  rows.append(x)
print(len(seen),'of 24 batches, prefix checks',len(checks),max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 Path('raw.sha256').write_text(''.join(f'{k}  {v.parent.name}/{v.stem}.raw\n' for k,v in hashes.items()))
 print('worst endpoint energy error',max(x['energy'] for x in rows))
 groups={}
 for x in rows:groups.setdefault(tuple(x[k] for k in ['arm','beta','h','dt','eps','noise','stop']),[]).append(x)
 for key,g in sorted(groups.items()):
  print(*key,len(g),'min fractions',min(x['retention'] for x in g),min(x['scaled'] for x in g),'infer,readout,timing,physical,fixed joint,scaled joint,firstpass,combined',*[sum(x[k] for x in g) for k in ('inferred','readout','timing','physical','joint','scaled_joint','firstpass','combined')])
 assert max(checks,default=0)<1e-7
# The 100 percent run in R1364 repeats R1357 on each mesh.
groups={}
def register(x,arm,beta):
 if x['noise']!=1e-6:return
 key=(x['h'],x['dt'],x['eps'],x['stop'],beta)
 g=groups.setdefault(key,{})
 assert arm not in g
 g[arm]=dict(drift=x['drift'],absolute=x['drift']*abs(x['charge0']),retention=x['retention'],initial=x['initial'],combined=x['combined'])
for x in rows:register(x,x['arm'],x['beta'])
for f in Path('../../round1364/partition/results').glob('*/*.out'):
 b=int(f.stem.split('_')[4])/100
 for x in json.loads(f.read_text())['rows']:
  if b==1:
   for step in [.8,.7,.6,.5]:register(x,'base',step)
  elif b in [.8,.7,.6,.5]:register(x,'both',b)
out=[]
for k,g in sorted(groups.items()):
 if len(g)!=4:continue
 r=dict(zip(['h','dt','eps','stop','beta'],k))
 for arm,x in g.items():
  for metric,v in x.items():r[arm+'_'+metric]=v
 for metric in ['drift','absolute','retention','initial']:
  r['interaction_'+metric]=g['both'][metric]-g['ordinary'][metric]-g['central'][metric]+g['base'][metric]
 r['central_lower']=g['central']['absolute']<g['ordinary']['absolute']
 out.append(r)
print('complete comparisons',len(out),'of 180')
if out:
 with open('factorial.csv','w') as f:
  w=csv.DictWriter(f,out[0]);w.writeheader();w.writerows(out)
