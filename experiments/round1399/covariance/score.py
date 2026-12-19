from pathlib import Path
import csv,json,collections
files=sorted(Path('results/1356').glob('*/*.out'))
groups=collections.defaultdict(list);rows=[]
for f in files:
 a=json.loads(f.read_text())
 assert len(a)==10
 for r in a:groups[r['h'],r['dt'],r['noise'],r['contrast']].append(r)
 rows+=a
print(len(files),'of 24 batches',len(rows),'decisions')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k,g in sorted(groups.items()):
  print(k,len(g),'accepted valid original corrected oldJoint joint',*[sum(x[j] for x in g) for j in ('accepted','valid','original','hit','oldJoint','joint')],max((x['local'] for x in g if x['valid']),default=None))
