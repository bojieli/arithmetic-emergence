from pathlib import Path
import csv,json
files=sorted(Path('results/1370').glob('*/*.out'))
rows=[x for f in files for x in json.loads(f.read_text())]
assert len(rows)==120*len(files)
trials={}
for x in rows:
 key=tuple(x[k] for k in ('beta','h','dt','eps','noise'))
 t=trials.setdefault(key,{})
 k=x['detector'],x['c'],x['method']
 assert k not in t
 t[k]=x
assert len(trials)==10*len(files) and all(len(t)==12 for t in trials.values())
first=[t['inferred',1200,'end'] for t in trials.values()]
print(len(files),'of 24 batches',sum(r['available'] for r in first),'available of',len(first),3*sum(r['checked'] for r in first),'metric checks')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
wins=total=0
for key,t in sorted(trials.items()):
 if key[-1]!=1e-6:continue
 r=t['inferred',1200,'end']
 if not r['available']:continue
 a,b=[t['inferred',c,'fit']['fixed'] for c in (1200,15000)]
 if key[-2] in (0,.006):
  total+=1;wins+=b<a
 if key[-2] in (0,.006) or r['combined']:
  print(key[:-1],r['combined'],'gap,known,cycles,fixed short,long',*[round(v,7) for v in (r['peak'],t['known',1200,'end']['peak'],r['cycles'],a,b)])
print('long fit improved',wins,'of',total)
