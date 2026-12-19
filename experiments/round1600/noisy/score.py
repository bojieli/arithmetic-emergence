import json,pathlib,csv
files=sorted(pathlib.Path('results').glob('*/*/*.out'))
assert len(files)==24
rows=[x for f in files for x in json.loads(f.read_text())]
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for noise in [1e-6,1e-5]:
 for start in [1204,2600]:
  for length in (32,120):
   a=[r for r in rows if (r['noise'],r['start'],r['length'])==(noise,start,length)]
   print(noise,start,length,len(a),*[(k,round(min(v),2),round(max(v),2),sum(y>500 for y in v)) for k in ['peak','witness'] for v in [[r[k] for r in a]]])
