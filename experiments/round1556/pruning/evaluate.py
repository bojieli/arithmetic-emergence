from pathlib import Path
import json,csv
base=Path('../../round1555/shared')
refs={(int(r['seed']),float(r['target'])):r for r in csv.DictReader(open(base/'summary.csv'))}
rows=[]
for f in sorted(Path('results/1334').glob('*/*.out')):
 for r in json.loads(f.read_text()):
  ref=refs[r['seed'],r['target']]
  assert r['original']==int(ref['oldmissed'])
  rows.append(dict(old=ref['oldexact']=='True',**r))
assert len({(r['seed'],r['target']) for r in rows})==len(rows)==40
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
for level in sorted({r['target'] for r in rows}):
 g=[r for r in rows if r['target']==level]
 print(level,*[sum(r[k] for r in g) for k in ['original','miss32','miss16','miss8','missing','symmetric','old','accepted','exact','speed']],min(r['gap'] for r in g),'lost',[r['seed'] for r in g if r['old'] and not r['exact']])
