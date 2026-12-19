from config import *
from forecast import J0
import json
from math import sqrt,pi
from array import array
predictions=json.loads(Path('forecast.json').read_text())
c2=.04*(25+K)
def evaluate(rows,d,width,amp,upper,blend):
 Q=rows[0][0]
 raw=[u[1]/u[0] for u in rows]
 x=[.5*(x+y) for x,y in zip(raw,raw[1:])]
 velocity=[u[2]/u[0] for u in rows[:-1]]
 v=[u-velocity[0] for u in velocity]
 a=[(p-q)/.2 for p,q in zip(v[1:],v[:-1])]
 eta=-.001*J0(amp)/(4*pi*c2*d*abs(d))
 exp=predictions[('blend' if blend else 'full')+('upper' if upper else 'lower')]
 pred_v=exp['velocity']*eta
 pred_x=exp['position']*eta
 track=[u*eta for u in exp['track']]
 result=dict(Q=Q,Q_drift=max(abs(u[0]/Q-1) for u in rows),
    continuity=max(abs((raw[i+1]-raw[i])/.2-u) for i,u in enumerate(velocity)),
    boundary=max(abs(u[2]-u[3])/abs(u[0]) for u in rows),
    max_abs_over_signed=max(abs(u[4]/u[0]) for u in rows),
    max_outside=max(u[9]/u[4] for u in rows),
    initial_v=velocity[0],delta_v=v[-1],delta_x=x[-1]-x[0],
    mean_a=v[-1]/8,range_a=[min(a),max(a)],point_ratio=v[-1]/(8*c2*eta),
    local_gradient_over_point=.001*sum(u[8]/u[0] for u in rows[:40])/(40*eta),
    end_intensity_center=rows[40][6]/rows[40][5],end_width=sqrt(rows[40][7]/rows[40][5]))
 if exp:
  result.update(velocity_prediction=pred_v,position_prediction=pred_x,velocity_ratio=v[-1]/pred_v,
      position_ratio=(x[-1]-x[0])/pred_x,trace_error=sqrt(sum((p-q)**2 for p,q in zip(v,track))/sum(q*q for q in track)))
 return dict(summary=result,position=x,velocity=velocity,acceleration=a,charge=[u[0] for u in rows])
def study(key):
 out={}
 logs=[tuple(map(float,l.split()[1:])) for l in Path(key+'.log').read_text().splitlines() if l.startswith('trial ')]
 assert logs==[(d*5,m,s,r,w) for d,m,s,r,w in trials(key).values()]
 with open(key+'.bin','rb') as f:
  for name,(d,m,s,r,w) in trials(key).items():
   v=array('d')
   v.fromfile(f,42*11)
   if sys.byteorder!='little':v.byteswap()
   rows=[v[t*11:t*11+11] for t in range(42)]
   if name=='onlysource':
    out[name]=dict(peak_norm=max(q[5] for q in rows),peak_charge=max(abs(q[0]) for q in rows))
    continue
   out[name]=evaluate(rows,d,w,params(key)[-1],r,params(key)[2])
   z=out[name]['summary']
   print(key,name,'Q',z['Q'],'drift',z['Q_drift'],'continuity',z['continuity'],'dv',z['delta_v'],'dx',z['delta_x'],'point ratio',z['point_ratio'],'trace',z.get('trace_error'),flush=True)
  assert not f.read()
 Path(key+'.json').write_text(json.dumps(out,indent=1))
def summary():
 data={key:json.loads(Path(key+'.json').read_text()) for key in keys}
 def q(key,name):return data[key][name]['summary']
 rows=[v['summary'] for trial in data.values() for v in trial.values() if 'summary' in v]
 out={k:max(t[k] for t in rows) for k in ('Q_drift','continuity','boundary')}
 for branch in ('lower','upper'):
  n='reference' if branch=='lower' else 'upper'
  def v(key,name=n):return q(key,name)['delta_v']
  for law in ('main','blend'):
   ref=v(law)
   z=out[law+branch]={}
   z['controls']={k:v(law,branch+k)/ref for k in ('free','charged','neutral')}
   z['distance']={d:v(law,branch+str(d))/ref*(d/60)**2 for d in (56,64)}
   for control in ('off','reverse'):
    z[control]=v(('' if law=='main' else 'blend')+control)/ref
   if law=='main':
    z['volume']=v('large')/ref
    z['mirror']=v('fold')/v('isolated')
    z['smallbox']=v('fold')/ref
    z['regulator']=v('sextic')/ref
    z['halfsource']=4*v('halfsource')/ref
    z['blend']=v('blend')/ref
 print(out)
 Path('summary.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':
 for arg in sys.argv[1:] or [*keys,'summary']:
  if arg=='summary':summary()
  else:study(arg)
