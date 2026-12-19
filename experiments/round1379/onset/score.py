from pathlib import Path
import csv,json
files=sorted(Path('results/1370').glob('*/*.out'))
rows=[x for f in files for x in json.loads(f.read_text())]
assert len(rows)==10*len(files)
print(len(files),'of 24 batches',len(rows)*4,'decision checks')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for x in sorted(rows,key=lambda x:(x['beta'],x['h'],x['dt'],x['eps'])):
  if x['noise']==1e-6 and x['eps'] in (0,.006):print(*[x[k] for k in ('beta','h','dt','eps','earliest','limiter','charge','added','loss','passed')])
