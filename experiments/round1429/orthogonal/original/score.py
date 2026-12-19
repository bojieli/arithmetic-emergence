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
 assert len(a)==40
 refs=list(Path('../../round1397/projection/results').glob('*/'+f.name.replace('_'+str(seed)+'.out','_158.out')))
 if refs:
  ref,=refs
  old=json.loads(ref.read_text())['rows']
  for x,y in zip(a[:8],old[:8],strict=True):
   for k in ['initial','nonneutral','charge0','retention','scaled','drift','energy','rate0','rate1','firstpair']:
    checks.append(abs(x[k]-y[k]))
 for x in a:
  x.update(frequency=data['frequency'],ratio=data['ratio'])
 for j,x in enumerate(a):
  assert x['component']==['zero','full','full','perpendicular','perpendicular'][j//8]
  assert (x['scale'],x['h'],x['dt'],x['seed'],x['stop'],x['noise'],x['eps'])==(s,h,d,seed,[4800,7500,15000,30000][j%4],[1e-6,1e-5][j//4%2],[0,.006,-.006,.006,-.006][j//8])
  assert all(math.isfinite(v) for v in x.values() if v is not None and not isinstance(v,str))
  assert not x['joint'] or x['scaled_joint']
  x['beta']=pct/100
  rows.append(x)
print(len(seen),'of 24 batches, prefix checks',len(checks),max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 Path('raw.sha256').write_text(''.join(f'{k}  {v.parent.name}/{v.stem}.raw\n' for k,v in hashes.items()))
 print('worst endpoint energy error',max(x['energy'] for x in rows))
 groups={}
 for x in rows:groups.setdefault(tuple(x[k] for k in ['beta','h','dt','component','eps','noise','stop']),[]).append(x)
 for key,g in sorted(groups.items()):
  print(*key,len(g),'min fractions',min(x['retention'] for x in g),min(x['scaled'] for x in g),'infer,readout,timing,physical,fixed joint,scaled joint,firstpass,combined',*[sum(x[k] for x in g) for k in ('inferred','readout','timing','physical','joint','scaled_joint','firstpass','combined')])
 assert max(checks,default=0)<1e-7

for x in rows:
 if x['component']=='zero' and x['noise']==1e-6:
  print('odd and even',*[x[k] for k in ('beta','h','dt','stop','parOdd','perpOdd','fullOdd','oddResidual','parEven','perpEven','fullEven','evenResidual')])
 for h,d in [(1,.125),(1,.0625),(.5,.0625)]:
  g=[r for r in rows if r['h']==h and r['dt']==d and r['noise']==1e-6 and r['stop']==30000]
  seeds=set(r['seed'] for r in g)
  def passed(mode):
   return sum(all(r['combined'] for r in g if r['seed']==s and r['component'] in ['zero',mode]) for s in seeds)
  print('paired',h,d,len(seeds),'full perpendicular smaller',passed('full'),passed('perpendicular'),sum(r['perpOdd']<r['fullOdd'] for r in g if r['component']=='zero'))
