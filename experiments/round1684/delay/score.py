import json
from pathlib import Path
for f in sorted(Path('results').glob('*/*/*.out')):
 data=json.loads(f.read_text())
 print(f,all(r[4] for r in data))
 for site,d,w,l,ok,err in data:
  if w==0:print(site,d,l,*[round(max(r[-1]),2) for r in data if r[0]==site and r[1]==d and r[3]==l])
