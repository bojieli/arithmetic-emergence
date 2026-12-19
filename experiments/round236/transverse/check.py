from pathlib import Path
import json,math,sys
q=json.loads(Path('results.json').read_text())
x=json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv)>1 else q
for d in q:
 assert x[d]['axial']<1.e-12 and x[d]['check']<1.e-10
 for k in ('rest','moving'):
  a=x[d][k]
  c=a['coeff']
  assert sum(map(abs,c))<=.0030000000000001
  assert abs(a['P']-q[d][k]['P'])<1.e-8
  u=[(r[0]-s[0],r[1]-s[1]) for r,s in zip(a['positive'],a['negative'])]
  dist=math.sqrt(sum((i+j)**2 for i,j in u)+sum((i-j)**2 for i,j in u[3:]))/(math.sqrt(8/5)*1.e-8)
  print(d,k,a['P'],a['point'],a['distance'],dist)
  assert abs(dist-a['distance'])<1.e-6 and dist<1.
