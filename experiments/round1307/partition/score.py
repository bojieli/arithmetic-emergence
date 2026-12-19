from jobs import schedule
from pathlib import Path
import math,csv,json,re
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set();rows=[];hashes={};checks=[]
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 scale,h,d,idx,_,seed=expected[f.name]
 result=json.loads(f.read_text())
 tag=result['sha256']
 assert re.fullmatch('[a-f0-9]{64}',tag) and tag not in hashes
 hashes[tag]=f
 case=result['rows']
 assert len(case)==40
 for i,x in enumerate(case):
  assert (x['h'],x['dt'],x['seed'],x['eps'],x['noise'],x['window'])==(h,d,seed,[0,.001,.003,.006,.01][i//8],[1e-6,1e-5][i%2],i//2%4)
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert x['joint']==(x['physical'] and x['inferred'])
  x["scale"]=scale;x["ratio"]=[.125,.25,.5,.75,1.,2.,4.,8.][idx];rows.append(x)
 if idx==4:
  name='_'.join(map(str,[scale,h,d,0,1,seed]))+'.out'
  refs=list(Path('../../round1301/equilibrium/results').glob('*/'+name))
  if refs:
   ref=json.loads(refs[0].read_text())
   checks.append(max(abs(x[k]-y[k]) for x,y in zip(case,ref['rows'],strict=True) for k in ('retention','drift','rate0','rate1','pair','pooled','physical')))
print('equal-profile checks',len(checks),max(checks,default=None))
if checks:assert max(checks)<1e-8
print(len(seen),'of',len(expected),'batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 Path('raw.sha256').write_text(''.join(f'{k}  {v.parent.name}/{v.stem}.raw\n' for k,v in hashes.items()))
 print('worst endpoint energy discrepancy',max(x['energy_error'] for x in rows))
 for grid in sorted({(x['ratio'],x['scale'],x['h'],x['dt'],x['eps'],x['noise']) for x in rows}):
  a=[x for x in rows if (x['ratio'],x['scale'],x['h'],x['dt'],x['eps'],x['noise'])==grid]
  groups=[a[i:i+4] for i in range(0,len(a),4)]
  assert all(len({x['seed'] for x in g})==1 and [x['window'] for x in g]==[0,1,2,3] for g in groups)
  def timing(g):return max(g[0][k] for k in ('pair','rate0','rate1'))<=.0005
  def retained(g):return min(x['retention'] for x in g)>=.5
  def physical(g):return all(x['physical'] for x in g)
  def inferred(g):return g[0]['pooled']
  def joint(g):return timing(g) and physical(g) and inferred(g)
  print(*grid,len(groups),'peak pair ppm',max(x['pair'] for x in a)*1e6,'minimum retention',min(x['retention'] for x in a),'timing,retained,physical,pooled,joint',*[sum(test(g) for g in groups) for test in [timing,retained,physical,inferred,joint]])
