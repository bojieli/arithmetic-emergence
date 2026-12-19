from config import *
from forecast import J0
import json
from math import pi,sqrt
from array import array
pred=json.loads(Path('forecast.json').read_text())
def measure(rows,a,ref,blend,upper):
 k=K/(ref*ref);c2=.04*(k+25*(1+K-k))
 eta=-.001*J0(a,ref)/(4*pi*c2*30**2)
 target=pred[('blend' if blend else 'full')+('upper' if upper else 'lower')+str(ref)]
 u=[row[1]/row[0]/ref for row in rows]
 x=[(a+b)/2 for a,b in zip(u,u[1:])]
 v=[row[2]/row[0] for row in rows[:-1]]
 dq=max(abs(row[0]/rows[0][0]-1) for row in rows)
 err=max(abs((u[t+1]-u[t])*(5*ref)-v[t]) for t in range(len(v)))
 cut=max(abs((row[2]-row[3])/row[0]) for row in rows)
 dv=v[-1]-v[0];dx=x[-1]-x[0]
 trace=[c*eta for c in target['track']]
 assert len(v)==len(trace)
 grad=.001*sum(row[8]/row[0] for row in rows[:-2])*ref/(len(v)-1)
 return dict(Q=rows[0][0],drift=dq,continuity=err,cut=cut,dv=dv,dx=dx,
    gradient_ratio=grad/eta,point_ratio=dv/(8*c2*eta),expectation=target['point_ratio'],
    velocity_error=dv/trace[-1]-1,position_error=dx/(eta*target['position'])-1,
    trace_error=sqrt(sum((a-v[0]-b)**2 for a,b in zip(v,trace))/sum(b*b for b in trace)),x=x,v=v)
def study(key):
 n,m,blend,ref,g,a=params(key)
 logs=[tuple(map(float,l.split()[1:])) for l in Path(key+'.log').read_text().splitlines() if l.startswith('trial ')]
 assert logs==[(150*ref,m,1,r,5) for m,r in trials(key).values()]
 out={}
 with open(key+'.bin','rb') as f:
  for name,(m,r) in trials(key).items():
   v=array('d');v.fromfile(f,(40*ref+2)*11)
   if sys.byteorder!='little':v.byteswap()
   rows=[v[t*11:t*11+11] for t in range(40*ref+2)]
   row=measure(rows,a,ref,blend,r)
   print(key,name,row['dv'],row['point_ratio'],row['trace_error'],row['continuity'],flush=True)
   out[name]=row
  assert not f.read()
 Path(key+'.json').write_text(json.dumps(out,indent=1))
def summary():
 data={key:json.loads(Path(key+'.json').read_text()) for key in keys}
 out={k:max(row[k] for trial in data.values() for row in trial.values()) for k in ('drift','continuity','cut')}
 for law in ('full','blend'):
  for branch in ('lower','upper'):
   label=law+branch
   out[label]=dict(refined_ratio=data[law+'2'][branch]['point_ratio']/data[law+'1'][branch]['point_ratio'])
   for ref in ('1','2'):
    key=law+ref;row=data[key][branch];v=row['dv']
    q={k:x for k,x in row.items() if k not in ('x','v')}
    q.update(free=data[key][branch+'free']['dv']/v,neutral=data[key][branch+'neutral']['dv']/v,
             volume=data[key+'large'][branch]['dv']/v,off=data['off'+ref][branch]['dv']/v)
    if ref=='1':q['single']=data[key+'single'][branch]['dv']/v
    if key=='blend2':q['halfsource']=4*data[key+'half'][branch]['dv']/v
    out[label][ref]=q
 print(out)
 Path('summary.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':
 for key in sys.argv[1:] or [*keys,'summary']:
  if key=='summary':summary()
  else:study(key)
