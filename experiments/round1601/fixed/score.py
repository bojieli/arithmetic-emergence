import json,pathlib,csv
files=sorted(pathlib.Path('results').glob('*/*/*.out'))
assert len(files)==24
rows=[x for f in files for x in json.loads(f.read_text())]
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for noise,design in [(1e-6,True),(1e-6,False),(1e-5,False)]:
 for length in (32,120):
  a=[r for r in rows if (r['noise'],r['design'],r['length'])==(noise,design,length)]
  print(noise,design,length,len(a),*[(k,round(min(v),2),round(max(v),2),sum(y>500 for y in v)) for k in ['fixed','minimum','average'] for v in [[r[k] for r in a]]])
