from pathlib import Path
import csv,json
files=sorted(Path('results').glob('*/*/*.out'));rows=[]
print(len(files),'of 72 batches')
for f in files:
 group=json.loads(f.read_text())
 for r in group:
  i,j,u,v=r['ticks'];a,b,c,d=r['phases']
  assert min(j-i,v-u)>=2400 and c<a<b<d and 1999*(j-i)-2001*(v-u)==r['excess']
  rows.append(dict(run=f.parts[1],file=f.stem,**r))
 for site in ('core','sensor'):
  g=[r for r in group if r['site']==site and r['valid']]
  print(f.parts[1],f.stem,site,len(g),sum(r['excess']>0 for r in g),max([(round(r['ppm'],3),r['i'],r['j'],r['k']) for r in g],default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
