from pathlib import Path
import json
R=json.loads(Path("results.json").read_text())
for key in R[0]['summary']:
 g=[r['summary'][key] for r in R[:9]]
 print(key,*[sum(d[x] for d in g) for x in ('right','wrong','silent')],max((d['max_error'] for d in g if d['max_error']!=None),default=None))
for d in R[:9]:
 print(d['N'],d['solo'],d['interference'])
for d in R[9:]:
 print(d['config'],d['summary']['global0'],d['summary']['all0'])
