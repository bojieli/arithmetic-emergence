from jobs import schedule
from pathlib import Path
import csv,json,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
paired={};controls={};rows=[];seen=set();checks=[];hashes={}
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,_,pct,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 digest=data['sha256']
 assert digest not in hashes
 hashes[digest]=f
 a=data['rows']
 assert len(a)==40
 variant=pct//100
 assert pct%100==32
 ref,=Path('../../round1415/width/results').glob('*/'+f.name.replace(f'_{pct}_158', '_32_158'))
 baseline=json.loads(ref.read_text())
 if variant==3:assert digest==baseline['sha256']
 for x,y in zip(a,baseline['rows'],strict=True):
  if x['eps']==0 or variant==3:
   for k,v in y.items():
    if v is None or isinstance(v,bool):assert x[k]==v
    else:checks.append(abs(x[k]-v))
 for noise in [1e-6,1e-5]:
  for t in [4800,7500,15000,30000]:
   g={x['eps']:x for x in a if x['noise']==noise and x['stop']==t}
   assert set(g)=={0,.003,-.003,.006,-.006}
   z,p,m=g[0],g[.006],g[-.006]
   assert p['odd']==m['odd'] and p['even']==m['even']
   inj=(p['initial']+m['initial'])/2-z['initial']
   assert inj>0
   for e,x in g.items():
    assert x['initial']==controls.setdefault((s,h,d,variant,e),x['initial'])
   trio=[z,p,m]
   paired[s,h,d,noise,t,variant]=dict(s=s,h=h,dt=d,noise=noise,stop=t,variant=variant,injection=inj,odd=p['odd'],even=p['even'],added=max(x['extra'] for x in trio),drift=max(x['drift'] for x in trio),retention=min(x['retention'] for x in trio),passed=all(x['combined'] for x in trio))
 for j,x in enumerate(a):
  assert (x['scale'],x['h'],x['dt'],x['seed'],x['stop'],x['noise'],x['eps'])==(s,h,d,seed,[4800,7500,15000,30000][j%4],[1e-6,1e-5][j//4%2],[0,-.003,.003,.006,-.006][j//8])
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert not x['joint'] or x['scaled_joint']
  x['beta']=.32
  x['variant']=variant
  rows.append(x)
print(len(seen),'of 24 batches, prefix checks',len(checks),max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 Path('raw.sha256').write_text(''.join(f'{k}  {v.parent.name}/{v.stem}.raw\n' for k,v in hashes.items()))
 print('worst endpoint energy error',max(x['energy'] for x in rows))
 groups={}
 for x in rows:groups.setdefault(tuple(x[k] for k in ['scale','variant','h','dt','eps','noise','stop']),[]).append(x)
 for key,g in sorted(groups.items()):
  print(*key,len(g),'min fractions',min(x['retention'] for x in g),min(x['scaled'] for x in g),'infer,readout,timing,physical,fixed joint,scaled joint,firstpass,combined',*[sum(x[k] for x in g) for k in ('inferred','readout','timing','physical','joint','scaled_joint','firstpass','combined')])
 assert max(checks,default=0)<1e-7
 with open('paired.csv','w') as f:
  w=csv.DictWriter(f,next(iter(paired.values())));w.writeheader();w.writerows(paired.values())
 for s in [1.375,1.5]:
  for j in range(4):
   g=[r for k,r in paired.items() if k[0]==s and k[3:]==(1e-6,30000,j)]
   if g:print('paired',s,j,len(g),sum(r['passed'] for r in g),max(r['added'] for r in g),max(r['drift'] for r in g))
 for (s,h,d,noise,t,j),r in sorted(paired.items()):
  if j or t!=30000 or noise!=1e-6:continue
  a=[paired.get((s,h,d,noise,t,i)) for i in range(4)]
  if all(a):
   v=[x['odd'] for x in a]
   print('odd ratios attenuation at original and wide, widening at original and reduced amplitude',s,h,d,v[2]/v[0],v[3]/v[1],v[1]/v[0],v[3]/v[2])
 if len(seen)==24:assert len(paired)==192
