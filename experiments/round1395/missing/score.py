from pathlib import Path
import json,csv,collections
files=sorted(Path('results/1351').glob('*/*.out'))
rows=[];groups=collections.defaultdict(list)
for f in files:
 a=json.loads(f.read_text())
 assert len(a)==4 and len({(x['eps'],x['noise']) for x in a})==4
 for x in a:
  assert x['exact']<=x['affected']
  groups[x['seed']==84,x['h'],x['dt'],x['eps'],x['noise']].append(x)
 rows+=a
print(len(files),'of 29 batches',len(rows),'full controls',sum(x['accepted'] and not x['exact'] for x in rows),'wrong accepted')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k,g in sorted(groups.items()):
  print(k,len(g),'affected exact accepted hit',*[sum(x[j] for x in g) for j in ('affected','exact','accepted','hit')],'min ratio gap, max rms',min(x['ratio'] for x in g),min(x['gap'] for x in g),max(x['rms'] for x in g))
