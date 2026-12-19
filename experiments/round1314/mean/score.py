from pathlib import Path
import csv,math,json
rows=[];seen=set()
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 b=json.loads((Path('../../round1313/shared')/f).read_text())['rows']
 a=json.loads(f.read_text())
 assert len(a)==len(b)==10
 for i,x in enumerate(a):
  y=b[2*(i%5)+i//5]
  assert (x['noise'],x['lam'])==(y['noise'],y['lam'])
  x.update({k:y[k] for k in ('eps','h','dt','seed','inferred','timing','physical','joint')})
  x['correct']=x['choice']==x['lam']
  x['speed']=abs(math.sqrt(x['B']/.95)-1) if x['B']>0 else None
  x['both']=bool(x['correct'] and x['speed'] is not None and x['speed']<.01)
  x['combined']=x['both'] and x['joint']
  rows.append(x)
print(len(seen),'of 147 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 groups={}
 for x in rows:groups.setdefault(tuple(x[k] for k in ('lam','eps','noise','h','dt')),[]).append(x)
 for key,g in sorted(groups.items()):
  print(*key,len(g),'correct,speed too,known joint,combined',*[sum(x[k] for x in g) for k in ('correct','both','joint','combined')],'choices',*[sum(x['choice']==k for x in g) for k in (None,0,.25,.5,.75,1)],'min separation',min(x['ratio'] for x in g))
