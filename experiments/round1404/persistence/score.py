from pathlib import Path
import csv,json,collections
files=sorted(Path('results').glob('*/*/*.out'))
rows=[];groups=collections.defaultdict(list)
for f in files:
 a=json.loads(f.read_text())
 assert len(a)==2
 for r in a:
  rows.append(r);groups[r['T'],r['h'],r['dt'],r['beta'],r['eps']].append(r)
print(len(files),'of 48 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k,g in sorted(groups.items()):
  if k[0]==15000 and k[-1]==0:
   assert all(all(x[j]==g[0][j] for j in x if j!='seed') for x in g)
   g=g[:1]
  def span(j):
   v=[x[j] for x in g if x[j]!=None]
   return (min(v),max(v)) if v else None
  print(k,len(g),'raw,600,longest,final,fraction',*[span(j) for j in ['raw','cross600','longest','signed','fraction']],sum(x['signed']<-.001 for x in g))
