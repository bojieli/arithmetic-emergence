import json
from pathlib import Path
for f in sorted(Path('.').glob('1*.json')):
 d=json.loads(f.read_text());n=2*len(d['files'])
 print(f.stem,n,'readings')
 for r in d['rows']:
  assert r['count']==n*(n-1)//2
  print(r['site'],r['arm'],r['count'],r['passed'],round(r['absolute'],2),round(r['worst'][0],2),round(r['peak'],5),*r['worst'][1:])
