import json
from pathlib import Path
def read(f):
 rows=json.loads(f.read_text())
 table={(r['start'],r['site'],r['arm']):r for r in rows}
 assert len(table)==len(rows)==20
 return table
for f in sorted(Path('results/1784').glob('*/*.out')):
 a=read(f)
 b=read(Path('../../round1781/phase/results/1771')/f.parent.name/f.name)
 for i in [1,3]:
  for start in [1204,15000]:
   group=[]
   for site in ['core','sensor']:
    for j in [0,1]:
     x=a[start,site,i+j]
     y=b[start,site,1+j]
     z=b[start,site,3+j]
     group.append([x['valid'] and y['valid'] and z['valid'],x['ppm'][2]/y['ppm'][2],x['spread'],x['ppm'][2],z['ppm'][2],max(x['ppm'][:2])])
   ok=all(v[0] for v in group)
   values=[max(c) for c in list(zip(*group))[1:]]
   print(f.stem,i,start,ok,ok and values[0]<.1 and values[1]<.05,*values)
