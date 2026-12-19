from pathlib import Path
import json
from collections import defaultdict
def rows(tag,run):
 for f in Path('../../'+tag+'/results/'+str(run)).glob('*/*.out'):
  size,h,d,_,_,seed=f.stem.split('_')
  yield (float(h),float(d)),seed,json.loads(f.read_text())
grids=[(.5,.125),(.5,.0625),(.25,.0625)]
for run in (1767,1768):
 data={}
 for grid,seed,rr in rows('round1773/residual',run):
  assert len(rr)==4
  data[grid,seed]={(r['site'],r['arm']):r for r in rr}
 for g,h in zip(grids,grids[1:]):
  ids=sorted(k for j,k in data if j==g and (h,k) in data)
  if not ids:continue
  for a in (1,3):
   pairs=[(data[g,k][site,a],data[h,k][site,a]) for k in ids for site in ('core','sensor')]
   valid=all(x['valid'] and y['valid'] for x,y in pairs)
   diffs=[max(abs(x['peak'][i]-y['peak'][i]) for x,y in pairs) for i in range(4)]
   print('refine',run,h,len(ids),a,valid,*[round(v,5) for v in diffs])
groups=defaultdict(dict)
for run in (1768,1775):
 for grid,seed,rr in rows('round1777/absolute',run):
  assert len(rr)==20
  for r in rr:
   if r['arm']==0:continue
   k=grid,r['width'],r['lag']
   ix=seed,r['arm']%2
   groups[k].setdefault(ix,{})[r['site']]=r
for k in sorted(groups):
 pairs=groups[k]
 assert all(set(v)=={'core','sensor'} for v in pairs.values())
 vals=[]
 for p in pairs.values():
  rows2=list(p.values())
  vals.append([all(x['valid'] for x in rows2),max(x['absolute'][0] for x in rows2),max(x['direct'][0] for x in rows2),max(x['peak'] for x in rows2),max(x['spread'] for x in rows2)])
 print('all',*k,len(vals),sum(v[0] for v in vals),sum(v[0] and max(v[1:3])<=500 for v in vals),sum(v[0] and max(v[1:3])<=500 and max(v[3:])<=.05 for v in vals),*[round(max(v[i] for v in vals),5) for i in range(1,5)])
