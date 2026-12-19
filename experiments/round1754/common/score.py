import json
from pathlib import Path
for f in sorted(Path('.').glob('1*.json')):
 d=json.loads(f.read_text());n=2*len(d['files'])
 for r in d['rows']:
  assert r['count']==n*(n-1)//2
  print(f.stem,n,r['site'],r['arm'],r['gate'],round(r['absolute'],3),round(r['worst'][0],3),r['span'][0],r['start'],r['end'],*[round(v,2) for v in r['means']])
