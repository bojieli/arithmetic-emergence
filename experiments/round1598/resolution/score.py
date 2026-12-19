import json,pathlib,csv
rows=[x for f in sorted(pathlib.Path('results').glob('*/*/*.out')) for x in json.loads(f.read_text())]
assert len({tuple(r[k] for k in ('seed','h','dt','width','pulse','length')) for r in rows})==len(rows)==72*5*61
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for width in [96,384,576]:
 for amp in [.002,.02]:
  a=[r for r in rows if r['width']==width and abs(r['pulse'])==amp]
  for length in [32,120,1200]:
   group=[r for r in a if r['length']==length]
   print(width,amp,length,*[(k,round(min(v),2),round(max(v),2),sum(y>500 for y in v)) for k in ['control','bound','paired'] for v in [[r[k] for r in group]]])
  print('crossings',sorted(set(r['length'] for r in a if r['control']<=500<r['bound'])))
