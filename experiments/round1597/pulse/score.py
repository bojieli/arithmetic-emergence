import json,csv,pathlib
rows=[x for f in sorted(pathlib.Path('results').glob('*/*/*.out')) for x in json.loads(f.read_text())]
assert len({tuple(r[k] for k in ('seed','h','dt','pulse','start')) for r in rows})==len(rows)==288
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for start in (1200,2600):
 for arm in (0,.002,-.002,.02,-.02,'pooled'):
  a=[r for r in rows if r['pulse']==arm and r['start']==start]
  print(start,arm,*[(k,round(min(b),3),round(max(b),3),sum(x>500 for x in b)) for k in ['bound','single'] for b in [[r[k] for r in a]]])
