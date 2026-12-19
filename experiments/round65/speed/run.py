from pathlib import Path
import math,cmath,json
out={}
for line in Path('samples.txt').read_text().splitlines():
 v=line.split()
 if v[0]=='wave':
  D=float(v[1]); wave=int(v[2]); value=float(v[3])
  if not wave:
   zero=value
   r=out[str(D)]={'slope':[],'cases':{}}
  else:
   k=math.tau*wave/200
   measured=(zero-value)/(.01*.04*k*k)
   theory=(math.sin(k*.1)**2+4*D*math.sin(k*.5)**2)/k**2
   assert abs(measured-theory)<1e-7
   r['slope'].append([measured,theory,D+.01])
  continue
 N,m,t,a,b=map(int,v[:5])
 o,c,x,y,tot,local,fixed,mirror=map(float,v[5:])
 Z=complex(x,y)
 pred=3*round(cmath.phase(Z)*5/math.tau)%5 if abs(Z)>1e-24 else None
 r['cases'].setdefault(str(m),[]).append([t,a,b,pred,pred==a*b%5,math.sqrt(abs(Z))])
for D,r in out.items():
 print(D,r['slope'])
 for k,cases in r['cases'].items():
  assert len(cases)==175
  print(k,sum(c[4] for c in cases), 'min',min(c[5] for c in cases))
assert len(out)==3
Path('results.json').write_text(json.dumps(out,indent=1))
