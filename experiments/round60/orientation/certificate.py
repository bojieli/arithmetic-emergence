"""Post-X analysis of robustness to additive error in the projected disk, before squaring."""
import json,math,cmath
from pathlib import Path
def evaluate(z):
 results=[]
 for panel in z:
  if panel['m']!=300:continue
  d=panel['axis'];rows=[]
  for r in panel['rows']:
   if r['blank']:continue
   q=r['readers']['point'];m=q['coherence']
   assert m>0
   x=complex(*q['Q'])*cmath.exp(-2j*math.tau*r['a']*r['b']/5)
   x=x*m/abs(x)
   ratio=math.sqrt(max(0,1-x.real)/(1+x.real))
   slack=math.sin(math.pi/5)*x.real-math.cos(math.pi/5)*abs(x.imag)
   assert abs(slack)>1e-12 and (slack>0)==q['correct']
   if ratio<math.tan(math.pi/10):assert q['correct']
   rows.append(dict(axis=d,a=r['a'],b=r['b'],time=r['time'],coherence=m,rotated=[x.real,x.imag],ratio=ratio,
      phase_error_degrees=math.degrees(abs(cmath.phase(x)))/2,slack=slack,L2_radius=math.sqrt(1+slack)-1 if slack>0 else 0))
  out=dict(axis=d,correct=sum(q['slack']>0 for q in rows),sufficient=sum(q['ratio']<math.tan(math.pi/10) for q in rows),
     min_coherence=min(q['coherence'] for q in rows),worst=max(rows,key=lambda q:q['phase_error_degrees']),minimum=min(rows,key=lambda q:q['slack']))
  print(out)
  out['cases']=rows;results.append(out)
 if len(z)==4:Path('certificate.json').write_text(json.dumps(results,indent=1)+'\n')
if __name__=='__main__':evaluate(json.loads(Path('results.json').read_text()))
