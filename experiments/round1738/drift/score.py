import json
from pathlib import Path
for f in sorted(Path('.').glob('1*.json')):
 d=json.loads(f.read_text())
 for site in ['sensor','core']:
  rows=[r for r in d['rows'] if r['site']==site]
  for key in ['peak','absolute','endpoint','within']:
   print(f.stem,len(d['files']),site,key,round(rows[0][key],5),*[round(max(r[key] for r in rows if r['arm'] and r['adjusted']==adj),5) for adj in (False,True)])
