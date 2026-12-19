from pathlib import Path
import json,csv
files=sorted(Path('results').glob('*/*/*.out'))
rows=[r for f in files for r in json.loads(f.read_text())]
assert len(files)==72 and len(rows)==432
def key(r):return tuple(str(r[k]) for k in ('seed','h','dt','width','pulse','label'))
d={key(r):r for r in rows}
assert len(d)==432
ref=[r for r in csv.DictReader(open('../../round1609/compact/summary.csv')) if r['noise']=='1e-05' and r['label'] in ('dense','3592_16')]
assert len(ref)==sum(x['original'] for x in rows)
assert max(abs(float(r[k])-d[key(r)][k]) for r in ref for k in ['32','120','1200'])<1e-5
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
for label in ('dense','3592_16'):
 for h,d in [(1,.125),(1,.0625),(.5,.0625)]:
  for width in (96,384,576):
   a=[r for r in rows if (r['label'],r['h'],r['dt'],r['width'])==(label,h,d,width)]
   def count(k):return sum(all(r[k] for r in a if r['seed']==s) for s in range(146,153))
   print(label,h,d,width,'original identified valid pass wrongArms seed145',*[count(k) for k in ('original','identified','valid','passed')],sum(x['wrong'] for x in a),all(x['passed'] for x in a if x['seed']==145))
