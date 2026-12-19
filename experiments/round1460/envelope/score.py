from pathlib import Path
import csv,json
rows=[json.loads(p.read_text()) for p in sorted(Path('results').glob('*/*/*.out'))]
assert len(rows)==len({(r['h'],r['dt'],r['s']) for r in rows})
print(len(rows),'of 24 batches',len(rows)*4,'checks')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:print(*(round(r[k],6) for k in ('h','dt','s','ordinary','central','gap','lateFloor1','latecentral','lategap')))
