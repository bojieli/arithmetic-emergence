import json,math,sys
from pathlib import Path
q=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else 'results.json').read_text())
for d,c in q.items():
 for name,trials in c.items():
  z=trials[-1]
  u=[(x[0]-y[0],x[1]-y[1]) for x,y in zip(z['a'],z['b'])]
  v=[x-y for x,y in zip(z['x'],z['y'])]
  s=math.sqrt(8/5)*1.e-8
  total=math.sqrt(sum((x/1.e-12)**2 for x in v)+(sum((x+y)**2 for x,y in u)+sum((x-y)**2 for x,y in u[3:]))/s**2)
  print(d,name,z['distance'],z['patch'],z['sine_max'],total)
  assert total<1 and abs(total-z['distance'])<.0001 and abs(z['patch'])>1.e-6 and z['sine_max']<1.e-12
