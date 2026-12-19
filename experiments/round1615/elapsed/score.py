import csv,json
from pathlib import Path
rows=[r for f in sorted(Path('results').glob('*/*/*.out')) for r in json.loads(f.read_text())]
def key(r):return tuple(str(r[k]) for k in ('seed','h','dt','noise','width','pulse','label'))
ref={key(r):r for file,noise in [('1609/compact','1e-06'),('1611/transfer','1e-05')] for r in csv.DictReader(open('../../round'+file+'/summary.csv')) if r['noise']==noise and r['label'] in ('dense','3592_16')}
assert len({key(r) for r in rows})==len(rows)==len(ref)==864
assert all(ref[key(r)]['passed']=='True' for r in rows)
assert max(abs(float(ref[key(r)][k])-r[k]) for r in rows for k in ['gap','32','120','1200'])<1e-6
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for noise in [1e-6,1e-5]:
 for label in ['dense','3592_16']:
  for h,d in [(1,.125),(1,.0625),(.5,.0625)]:
   a=[r for r in rows if (r['h'],r['dt'],r['label'],r['noise'])==(h,d,label,noise) and r['seed']!=145]
   print(noise,label,h,d,'complete by width',*[sum(max(r['individual'] for r in a if r['width']==width and r['seed']==seed)<=.05 for seed in range(146,153)) for width in (96,384,576)],'max abs, common, paired, final paired',*[round(max(r[k] for r in a),6) for k in ('individual','common','paired','pairedFinal')])
