from choose import *
from collections import Counter
a=json.loads(Path('operators.json').read_text());s=json.loads(Path('linear.json').read_text())
for d,t in s.items():
 stats=a[d]['stats']
 print('d',d,[(k,max(x[k] for x in stats)) for k in ('exact_norm','band_norm','exact_error','band_error')])
 for key,v in t[r['ref']].items():
  x=[q[key] for k,q in t.items() if k!=r['ref']]
  print(d,key,v,'nearest',min([z['score'] for z in x if z['score'] is not None] or [None]),'negative states',Counter(h['state'] for h in x))
