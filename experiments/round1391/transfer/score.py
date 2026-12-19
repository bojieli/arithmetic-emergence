from pathlib import Path
import csv,json
files=sorted(Path('results/1343').glob('*/*.out'))
rows=[x for f in files for x in json.loads(f.read_text())]
print(len(files),'of 24 batches',len(rows),'records')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for e in (.003,.006,.01):
  g={}
  for x in rows:
   if x['eps']!=e:continue
   if e==.006 and x['seed']==145 and x['dt']==.125:
    assert x['peak']<=json.loads(Path('gains.json').read_text())[x['location']][2]+1e-10
    continue
   k=x['seed'],x['h'],x['dt']
   g.setdefault(k,{})[x['location']]=x
  print(e,len(g),'site observer worst',*[max((v[l]['peak'] for v in g.values() if l in v),default=None) for l in ('site','observer')],'rates,all',*[sum(len(v)==2 and all(x['peak']<=.0005 and (x['other'] or not gates) for x in v.values()) for v in g.values()) for gates in (False,True)])
