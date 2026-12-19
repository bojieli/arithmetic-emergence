import math,json,csv
from fractions import Fraction as F
from pathlib import Path
seen=set();rows=[]
for f in sorted(Path('results/1560').glob('*/*.out')):
 ref=Path('../../round1587/minimax')/f
 if not ref.exists():continue
 opt=json.loads(ref.read_text())
 assert f.name not in seen
 seen.add(f.name)
 for r in json.loads(f.read_text()):
  info={k:r[k] for k in ['seed','h','dt','target','loc']}
  info['motivating']=r['seed'] in [3801,3807] and r['h']==1 and r['dt']==.125
  for label in ['fixed','scan']:
   a,b=r[label]
   if label=='fixed':assert (a[0],b[0])==(1465.5,8387.5)
   lo,hi=sorted(F(x[1])/F(x[2]) for x in [a,b])
   z=lo/hi
   info[label]=1e6*(1-math.sqrt(float(z)))
   info[label+'Reject']=z<F(1999,2000)**2
   if label=='scan':info.update(minTime=a[0],maxTime=b[0])
  assert info['scan']+1e-7>=info['fixed']
  if r['loc']!='exact':
   value,=[v['upper'] for v in opt if v['target']==r['target'] and v['interval']=='all' and v['loc']==r['loc']]
   assert value+1e-10>=info['scan']*1e-6
  rows.append(info)
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in sorted(set((r['h'],r['dt'],r['target'],r['loc']) for r in rows)):
  g=[r for r in rows if (r['h'],r['dt'],r['target'],r['loc'])==k]
  print(k,len(g),'fixed and scan rejections',*[sum(r[l+'Reject'] for r in g) for l in ['fixed','scan']],'minimum fixed, maximum scan',min(r['fixed'] for r in g),max(r['scan'] for r in g))
