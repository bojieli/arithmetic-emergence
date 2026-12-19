import forecast as f
from foundation import *
import testband
verify('protocol');verify('freeze')
raw=Path('predictions.json').read_bytes()
assert f.forecasts()==raw
original=f.load
f.load=lambda path:original('first_rest.txt')
fake=json.loads(f.forecasts());f.load=original
truth=json.loads(raw)
count=0
for row,other in zip(truth,fake):
 for case,control in zip(row['cases'],other['cases']):
  for x,y in zip(case['pred'],control['pred']):
   for method in ['shift','tangent']:
    assert x['values'][method]==y['values'][method]
    count+=1
print(count,'predictions exactly independent of the stationary second record')
if Path('results.json').exists():
 d=json.loads(Path('results.json').read_text())
 assert d['complete'] and len(d['runs'])==12
 print('completed',d['summary']['0']['all']['total'])
