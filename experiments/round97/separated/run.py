from math import tan,pi
from cmath import exp
import json
from pathlib import Path
axes=[exp(-2j*pi*i/5) for i in range(5)]
def classify(v,cut):
 for j,r in enumerate(axes):
  z=v*r
  if abs(z.real)>cut and abs(z.imag)<tan(pi/20)*abs(z.real):return j
 return None
def receive(series,cut):
 prev=None
 for t,v in series:
  q=classify(v,cut)
  if q is not None and q==prev:return t,q
  prev=q
 return None,None
records={};peak=0
for phase in range(8):
 for l in Path(f'{phase}.log').read_text().splitlines():
  p,a,b,t,u,v,x=l.split()
  assert phase==int(p)
  records.setdefault((phase,int(a),int(b)),[]).append((int(t),complex(float(u),float(v))))
  peak=max(peak,float(x))
assert peak<2 and len(records)==288
out=[]
for cut in (4e-8,1e-8,2.5e-7):
 totals=[]
 for (phase,a,b),series in records.items():
  assert [t for t,v in series]==list(range(-1,25))
  t,z=receive(series,cut)
  active=min(a,b)>=0
  passed=z==a*b%5 and t>=1 if active else z is None
  totals.append(dict(phase=phase,a=a,b=b,active=active,passed=passed,t=t,pred=z,amp=max(abs(v) for t,v in series)))
 pairs=[r for r in totals if r['active']];ctrl=[r for r in totals if not r['active']]
 delays=[r['t'] for r in pairs if r['passed']]
 print(cut,sum(v['passed'] for v in pairs),sum(v['pred'] is None for v in pairs),sum(not v['passed'] for v in ctrl),min(delays,default=None),max(delays,default=None),min(v['amp'] for v in pairs),max(v['amp'] for v in ctrl))
 out.append(dict(cut=cut,rows=totals))
Path('results.json').write_text(json.dumps(dict(peak=peak,trials=out),indent=1))
