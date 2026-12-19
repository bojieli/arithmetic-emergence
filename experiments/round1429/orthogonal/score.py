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

paired=[]
for x in rows:
 if x['component']=='zero' and x['noise']==1e-6:
  print('odd and even',*[x[k] for k in ('seed','h','dt','stop','fullOdd','perpOdd','fullEven','perpEven')])
for h,d in [(1,.125),(1,.0625),(.5,.0625)]:
 for noise in [1e-6,1e-5]:
  g=[r for r in rows if r['h']==h and r['dt']==d and r['noise']==noise and r['stop']==30000]
  seeds=sorted(set(r['seed'] for r in g))
  for seed in seeds:
   z=[r for r in g if r['seed']==seed]
   assert len(z)==5
   def passed(mode):
    a=[r for r in z if r['component'] in ('zero',mode)]
    assert len(a)==3 and {r['eps'] for r in a}=={0,-.006,.006}
    return all(r['combined'] for r in a)
   control,=[r for r in z if r['component']=='zero']
   record={k:control[k] for k in ['seed','h','dt','noise','frequency','ratio','fullOdd','perpOdd','fullEven','perpEven']}
   record.update(full=passed('full'),perpendicular=passed('perpendicular'),smaller=control['perpOdd']<control['fullOdd'])
   paired.append(record)
  selected=[r for r in paired if (r['h'],r['dt'],r['noise'])==(h,d,noise)]
  assert len(selected)==len(seeds)
  print('paired',h,d,noise,len(seeds),'full perpendicular smaller',*[sum(r[k] for r in selected) for k in ['full','perpendicular','smaller']])
if paired:
 with open('paired.csv','w') as f:
  w=csv.DictWriter(f,paired[0]);w.writeheader();w.writerows(paired)
