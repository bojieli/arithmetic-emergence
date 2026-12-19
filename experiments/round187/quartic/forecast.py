from pathlib import Path
import json,struct,math,statistics
cfg=json.loads(Path('predictions.json').read_text())
old=json.loads(Path('reference.json').read_text())
def quotient(r,i):
 x=r[i]/r[0];y=(r[i+1]-x*r[1])/r[0]
 return (y,(r[i+2]-x*r[2]-y*r[1])/r[0])
def measure(rows):
 x=[quotient(r,3) for r in rows]
 u=[quotient(r,6) for r in rows]
 g=[(r[9]/r[0],(r[10]-r[1]*r[9]/r[0])/r[0]) for r in rows]
 return dict(dv=[u[-2][i]-u[0][i] for i in range(2)],dx=[.5*(x[-1][i]+x[-2][i]-x[1][i]-x[0][i]) for i in range(2)],gradient=[statistics.mean(z[i] for z in g[:-2]) for i in range(2)],
            leak=max(abs(r[k]/r[0]) for r in rows for k in (1,2)),
            continuity=max(abs((b[i]-a[i])*5-c[i]) for a,b,c in zip(x,x[1:],u) for i in (0,1)))
def calculate():
 cases=[];checks=dict(leak=0,continuity=0,leading=0)
 for i in range(8):
  ds=cfg[i//2]['d']
  rows=list(struct.iter_unpack('<11d',Path(f'forecast{i}.bin').read_bytes()))
  assert len(rows)==42*(len(ds)+1)
  z=[measure(rows[42*j:42*j+42]) for j in range(len(ds)+1)]
  for k in ('leak','continuity'):checks[k]=max(checks[k],max(q[k] for q in z))
  out={str(d):{k:[x-y for x,y in zip(z[j+1][k],z[0][k])] for k in ('dv','dx','gradient')} for j,d in enumerate(ds)}
  for k in ('dv','dx','gradient'):
   p=1 if k=='gradient' else 2
   ref={str(y['d']):y['errors'][0]['pred']/.032**p for y in old['rows'] if y['case']==i and y['key']==k}
   scale=max(abs(a) for a in ref.values())
   checks['leading']=max(checks['leading'],max(abs((out[d][k][0]-v)/scale) for d,v in ref.items()))
  cases.append(out)
 return dict(checks=checks,cases=cases)
if __name__=='__main__':
 out=calculate()
 print(out['checks'])
 Path('frozen.json').write_text(json.dumps(out,indent=2)+'\n')
