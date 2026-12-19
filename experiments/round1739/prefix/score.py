from pathlib import Path
import json
for f in sorted(Path('.').glob('1*.json')):
 d=json.loads(f.read_text())
 for site in ['core','sensor']:
  for adj in [False,True]:
   rows=[r for r in d['rows'] if r['site']==site and r['adj']==adj]
   worst=max((max(e),i,r['arm']) for r in rows for i,e in enumerate(r['errors']))
   print(f.stem,len(d['files']),site,'corrected' if adj else 'original',all(r['gate'] for r in rows),*[round(z,5) for z in [rows[0]['peak'],max(r['peak'] for r in rows[1:]),worst[0]]],Path(d['files'][worst[1]]).stem[-4:],worst[2])
