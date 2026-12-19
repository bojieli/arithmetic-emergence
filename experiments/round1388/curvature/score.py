from pathlib import Path
import csv,json
files=sorted(Path('results/1370').glob('*/*.out'))
rows=[x for f in files for x in json.loads(f.read_text())]
print(len(files),'of 24 batches',len(rows),'of',2*len(files),'readable')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for x in sorted(rows,key=lambda x:(x['beta'],x['h'],x['dt'],x['eps'])):
  print(*[round(x[k],7) for k in ('beta','h','dt','eps','bound','spatial','mean','carrier','others','closure','sensitivity')], 'flag' if max(x['closure'],x['sensitivity'])>.001 else 'ok')
