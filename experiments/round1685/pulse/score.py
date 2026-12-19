import json
from pathlib import Path
for f in sorted(Path('results').glob('*/*/*.out')):
 data=json.loads(f.read_text())
 print(f,all(r[4] for r in data))
 for site,i,w,l,ok,err,late in data:
  if i==0:
   rows=[r for r in data if r[0]==site and r[2:4]==[w,l]]
   print(site,w,l,*[round(max(r[5]),2) for r in rows],'late',round(max(max(r[6]) for r in rows),2))
