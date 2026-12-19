from pathlib import Path
import csv,json,statistics,math,collections
files=list(Path('results/1357').glob('*/*.out'))
rows=[];groups=collections.defaultdict(list)
keys=['internal','cubic','quartic','second','radial','globaldrift']
print(len(files),'of 24 batches')
for f in sorted(files):
 a=json.loads(f.read_text())
 assert len(a)==20
 rows+=a
 for i in [0,10]:
  r=a[i+9];b=a[i+4]
  assert r['end']==15000 and b['end']==7500
  groups[r['h'],r['dt'],r['eps']].append([r[k]/b[k] for k in keys])
if rows:
 assert len(set((r['seed'],r['h'],r['dt'],r['eps'],r['end']) for r in rows))==len(rows)
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 print('max relative derivative error',max(r['error'] for r in rows))
 print('median late/early ratios',*keys)
 for k,g in sorted(groups.items()):
  print(k,len(g),*[round(statistics.median(v),6) for v in zip(*g)],'over twice',sum(x[0]>2 for x in g))
