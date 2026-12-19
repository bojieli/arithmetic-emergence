import json,pathlib,csv
files=sorted(pathlib.Path('results').glob('*/*/*.out'))
assert len(files)==24
rows=[x for f in files for x in json.loads(f.read_text())]
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for noise in [1e-6,1e-5]:
 for length in (32,120):
  for stride in (4,12,24,length):
   a=[r for r in rows if (r['noise'],r['stride'],r['length'])==(noise,stride,length)]
   assert len(a)==(48 if noise==1e-6 else 26)
   print(noise,length,stride,len(a),*[(k,round(min(v),3),round(max(v),3),sum(y>500 for y in v)) for k in ['worst','fraction','average'] for v in [[r[k] for r in a]]])
