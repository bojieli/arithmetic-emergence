from pathlib import Path
import csv,json,collections
files=sorted(Path('results').glob('*/*/*.out'))
rows=[];groups=collections.defaultdict(list)
for f in files:
 for x in json.loads(f.read_text()):
  x['source']=f.parents[1].name
  rows.append(x)
  if x['stop']==(15000 if x['source']=='1364' else 30000):
   groups[x['source'],x['beta'],x['eps'],x['noise']].append(x)
print(len(files),'of 48 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 v=[x['delta'] for x in rows if x['delta'] is not None]
 print('shared readings',len(v),max(v,default=None))
 for k,g in sorted(groups.items()):
  print(*k,len(g),'identified accepted exact known full lost',*[sum(x[s] for x in g) for s in ['identified','accepted','exact','known','full']],sum(x['known'] and not x['full'] for x in g))
