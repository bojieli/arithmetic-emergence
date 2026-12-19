from pathlib import Path
import json
data=json.loads(Path('results.json').read_text())
for t in (20,40):
 for method in ('tensor','w','x','raw'):
  rows=[v for v in data if v['t']==t and v['method']==method]
  assert len(rows)==9
  def totals(k):
   return (*(sum(v[k][i] for v in rows) for i in range(3)),max(v[k][3] for v in rows))
  pairs=[q for r in rows for q in r['rows'] if min(q['a'],q['b'])>=0]
  print(t,method,totals('main'),totals('control'),min(q['amp'] for q in pairs),max(q['amp'] for q in pairs))
