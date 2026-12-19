import json,sys
from pathlib import Path
a=json.loads(Path('results.json').read_text())
b=json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv)>1 else a
c=json.loads(Path('certificate.json').read_text())
for d,v in a.items():
 for label,z in v.items():
  x=b[d][label]
  assert abs(x['contrast']-z['contrast'])<1.e-10 and abs(x['noise']-z['noise'])<1.e-4
  assert abs(x['contrast']/x['forecast']-1)<2.e-6
  assert x['l1']<=.003 and x['noise']<1.
  assert (x['contrast']>1.e-6)==(label in ('drift','both'))
  if label not in ('drift','both'):assert c[d][label]['fresh']['combined']<1.10e6
print('12 profile pairs checked')
