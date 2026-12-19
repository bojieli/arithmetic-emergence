import csv
from pathlib import Path
key=lambda r:(float(r['h']),float(r['dt']),int(r['seed']))
def read(path):
 return [r for r in csv.DictReader(path.open()) if float(r['eps'])==.01 and float(r['noise'])==1e-6]
short=read(Path('../../round1292/joint/summary.csv'))
long=read(Path('summary.csv'))
assert len(short)==72 and len(set(map(key,short)))==72
for w in range(4):
 rows=[r for r in long if int(r['window'])==w]
 assert len(rows)==72 and set(map(key,rows))==set(map(key,short))
 extra=[float(r['extra']) for r in rows]
 print(w,len(rows),min(extra),max(extra),*(sum(r[k]=='True' for r in rows) for k in ('readable','inferred','joint')))
