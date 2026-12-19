import json,sys,math
from pathlib import Path
q=json.loads(Path('opt.json').read_text())
for k,z in q.items():
 assert sum(map(abs,z['pair']))<.003 and z['distance']<1.
 assert (z['target']>1.e-6)==(k=='3')
 print(k,z['distance'],z['target'])
 if len(sys.argv)>1:
  from dual_signal import history,np
  d=int(k);n=520*d
  a,u=np.array(z['pair']).reshape(2,n//2+1)@np.cos(2*np.pi/n*np.outer(np.arange(n//2+1),np.arange(n)))
  r,h=history(d,a,u);v,p=history(d,-a,-u)
  assert abs((h-p)-z['target'])<1.e-11 and abs(np.linalg.norm(r-v)/(math.sqrt(8/5)*1.e-8)-z['distance'])<1.e-4
