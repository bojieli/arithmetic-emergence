from pathlib import Path
import csv,json
def key(x):return tuple(float(x[k]) for k in ['h','dt','beta','start'])
ref={key(r):float(r['peak']) for r in csv.DictReader(open('../../round1410/common/summary.csv'))}
rows=[]
for f in Path('results').glob('1397/*/*.out'):
 for r in json.loads(f.read_text()):
  assert abs(r['peak']-ref[key(r)])<1e-10
  rows.append(r)
assert len(set(map(key,rows)))==len(rows)
print(len(rows)//2,'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in sorted(rows,key=key):
  if r['start']==15000:print(*(round(r[k],7) for k in ['h','dt','beta','peak','parallel','perp','error']))
