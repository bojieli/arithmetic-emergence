from pathlib import Path
import json
def read(run):
 return [r for f in Path(run).glob('results/1768/*/1.5_0.5_0.125_1_1_*.out') for r in json.loads(f.read_text())]
allrows=read('.')
late=read('../../round1769/adiabatic')
for site in ('core','sensor'):
 for arm,width in [(1,576),(3,2304)]:
  rows=[r for r in late if r['site']==site and r['arm']==arm and r['start']==15000]
  if rows:print('late',site,width,len(rows),all(r['valid'] for r in rows),min(r['worst'] for r in rows),max(r['worst'] for r in rows))
  for lag in [300,600]:
   rows=[r for r in allrows if r['site']==site and r['width']==width and r['lag']==lag]
   if rows:
    print('all',site,width,lag,len(rows),all(r['valid'] for r in rows),sum(max(r['absolute'][0],r['direct'][0])<=500 for r in rows),*[round(max(r[k][0] for r in rows),2) for k in ['absolute','direct']],*[round(max(r[k] for r in rows),4) for k in ['peak','spread']])
