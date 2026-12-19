from pathlib import Path
import runpy,csv,statistics,json,numpy as np,hashlib
api=runpy.run_path('../../round1517/prospective/score.py')
metrics,gains,decode=[api[n] for n in ('metrics','gains','decode')]
refs={(int(r['seed']),float(r['eps']),int(r['rep'])):r for r in csv.DictReader(open('../../round1548/repeats/summary.csv'))}
rows=[];checks=[]
for f in sorted(Path('results').glob('*/*/*.out')):
 rep=int(f.parts[1]);seed=int(f.stem.split('_')[-1])
 orig=Path('../../round1519/repeats')/f
 obs=np.fromfile(orig,dtype='<f8').reshape(2,56385,2)
 site=decode(Path('../../round1476/detector/results/1434')/f.parent.name/f.name,3)['site']
 for i,(e,y,m,r) in enumerate(zip([.003,.01],obs,json.loads(orig.with_suffix('.json').read_text()),json.loads(f.read_text()),strict=True)):
  assert all(m[k]==r[k] for k in m)
  assert r['ageHash']==hashlib.sha256(y.tobytes()).hexdigest()
  x=refs[seed,e,rep]
  row=dict(seed=seed,eps=e,rep=rep,oldRead=m['err'],newRead=r['adjusted'],other=x['other']=='True')
  for tag,v in [('old',y),('avg',y*r['factor'])]:
   a=dict(site=site[i*2],observer=v*gains['observer'][:2])
   z=metrics(a,2/3,float(x['launchWeight']),True)
   assert z is not None
   row[tag+'Pass']=bool(row['other'] and (tag=='old' or r['adjusted']<.05) and z[0]<=.05 and z[-1]<=.0005)
   for name,val in zip(['Gap','Late','Individual','Common','Rate'],z):
    row[tag+name]=val
    if tag=='old':checks.append(abs(val-float(x['launch'+name])))
  assert row['oldPass']==(x['launchPass']=='True')
  rows.append(row)
assert len(rows)==len(refs)==64 and max(checks)<1e-8
print(len(rows),'observations',len(checks),'checks',max(checks))
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for e in [.003,.01]:
 g=[r for r in rows if r['eps']==e]
 print(e,'passes',*[sum(r[tag+'Pass'] for r in g) for tag in ['old','avg']])
 for field in ['Gap','Individual','Rate']:
  a,b=[[statistics.median(r[tag+field] for r in g if r['seed']==s) for s in range(3301,3309)] for tag in ['old','avg']]
  print(field,sum(y<x for x,y in zip(a,b)),statistics.median(a),statistics.median(b))
 for r in g:
  if r['oldPass']!=r['avgPass']:print('change',r['seed'],r['rep'],r['oldPass'],r['avgPass'],r['oldGap'],r['avgGap'])
