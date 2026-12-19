import json,pathlib,csv
rows=[x for f in sorted(pathlib.Path('results').glob('*/*/*.out')) for x in json.loads(f.read_text())]
assert len({tuple(r[k] for k in ('seed','h','dt','width','arm','length','site','start')) for r in rows})==len(rows)==72*3*4*2*2
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for site in ['core','sensor']:
 for start in (1204,2600):
  for width in (96,384,576):
   for length in (32,120,920,1200):
    a=[r for r in rows if (r['site'],r['start'],r['width'],r['length'])==(site,start,width,length)]
    print(site,start,width,length,*[(k,round(min(v),2),round(max(v),2),sum(y>500 for y in v)) for k in ['plus','minus','both'] for v in [[r['paired'] for r in a if r['arm']==k]]])
