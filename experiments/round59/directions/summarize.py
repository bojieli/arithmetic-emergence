"""Extract counts without treating repeated outcomes as independent trials."""
import json
from pathlib import Path
def read(name):return json.loads(Path(name+'.json').read_text())
r=read('results');f=read('filter');p=read('pilot');c=read('coherence')
lines=['# Matched-volume results by time','','All rows include all 25 ordered operand pairs. Times follow the second input. Direct passes require the original phase estimate. Filtered passes allow the preceding detector reading in addition to the present one. A blank is an identically driven empty field. Spatial counts apply all volume comparisons jointly without decoding.','','| Heading | Time | Decode | Blank decode | Plane joint | Volume spatial | Volume joint | Filtered decode | Filtered volume joint | Lowest volume share |','|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
def spatial(x):return all(v for k,v in x['volume']['gates'].items() if k!='decode')
for axis,name in enumerate(['W','X','diagonal']):
 def matches(h):return h['axis']==axis and h['m']==300
 def records(k,b):return next(x for x in k if matches(x) and x['blank']==b)
 u=[x for x in r['summary'] if x['m']==300 and x['direction']==name]
 v=[x for x in r['records'] if matches(x) and x['blank']==0]
 z=records(f,0)['records']
 assert len(v)==225 and len(u)==len(z)==9
 for x,y in zip(u,z):
  assert x['correct']==y['direct'] and y['t']==5*x['time']
  a=sum(spatial(i) for i in v if i['tick']==y['t'])
  vals=[name,x['time'],x['correct'],x['blank_correct'],x['plane']['passed'],a,x['volume']['passed'],y['filtered'],y['filtered_volume'],f"{x['volume']['minima']['share']:.5f}"]
  lines.append('| '+' | '.join(map(str,vals))+' |')
 print(name,'direct plane spatial volume filtered-volume plane-only',sum(x['correct'] for x in v),sum(x['plane']['pass'] for x in v),sum(map(spatial,v)),sum(x['volume']['pass'] for x in v),sum(x['filtered_volume'] for x in z),sum(x['plane_only'] for x in u))
 print('minima',min(i['sep'] for i in v),min(i['magnitude'] for i in v),min(i['volume']['ratio'] for i in v),min(i['volume']['blank_ratio'] for i in v))
 for blank in (0,1):
  print('filter',records(f,blank)['totals'])
  print('pilot',records(p,blank)['totals'])
 print('primary',[(x['time'],x['q'],x['correct'],x['volume']) for x in u if x['time'] in (36,48)])
print('W width sensitivity',r['W_size_change'])
Path('counts.md').write_text('\n'.join(lines)+'\n')
