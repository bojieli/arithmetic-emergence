from config import *
from cases import strength,K,a0
import json
from math import sqrt,pi
from array import array
predictions=json.loads(Path('forecast.json').read_text())
c2=.04*(25+K)
def evaluate(rows,d,width,amp,upper):
 Q=rows[0][0]
 raw=[u[1]/u[0] for u in rows]
 x=[.5*(x+y) for x,y in zip(raw,raw[1:])]
 velocity=[u[2]/u[0] for u in rows[:-1]]
 v=[u-velocity[0] for u in velocity]
 a=[(p-q)/.2 for p,q in zip(v[1:],v[:-1])]
 eta=-.001*strength(amp)/(4*pi*c2*d*abs(d))
 exp=predictions[str(width)]
 pred_v=exp['end']['velocity']*eta
 pred_x=exp['end']['position']*eta
 track=[u['velocity']*eta for u in exp['track']]
 result=dict(Q=Q,Q_drift=max(abs(u[0]/Q-1) for u in rows),
    continuity=max(abs((raw[i+1]-raw[i])/.2-u) for i,u in enumerate(velocity)),
    boundary=max(abs(u[2]-u[3])/abs(u[0]) for u in rows),
    max_abs_over_signed=max(abs(u[4]/u[0]) for u in rows),
    max_outside=max(u[9]/u[4] for u in rows),
    initial_v=velocity[0],delta_v=v[-1],delta_x=x[-1]-x[0],
    mean_a=v[-1]/8,range_a=[min(a),max(a)],point_ratio=v[-1]/(8*c2*eta),
    local_gradient_over_point=.001*sum(u[8]/u[0] for u in rows[:40])/(40*eta),
    end_intensity_center=rows[40][6]/rows[40][5],end_width=sqrt(rows[40][7]/rows[40][5]))
 if not upper:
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
   out[name]=evaluate(rows,d,w,cases[key][2],r)
   z=out[name]['summary']
   print(key,name,'Q',z['Q'],'drift',z['Q_drift'],'continuity',z['continuity'],'dv',z['delta_v'],'dx',z['delta_x'],'point ratio',z['point_ratio'],'trace',z.get('trace_error'),flush=True)
  assert not f.read()
 Path(key+'.json').write_text(json.dumps(out,indent=1))
def summary():
 data={key:json.loads(Path(key+'.json').read_text()) for key in keys}
 def q(name='reference',key='main'):return data[key][name]['summary']
 allrows=[v['summary'] for r in data.values() for v in r.values() if 'summary' in v]
 v=q()['delta_v'];u=q('upper')['delta_v']
 out=dict(max_charge_drift=max(t['Q_drift'] for t in allrows),max_continuity=max(t['continuity'] for t in allrows),
      max_boundary=max(t['boundary'] for t in allrows),
      varied={k:q(key=k)['delta_v']/v*(4 if k=='halfsource' else 1) for k in keys},
      internal={k:q(k)['delta_v']/v for k in ('onlyprobe','neutral','charged')},
      distance={d:q('reference' if d==40 else str(d))['delta_v']/v*(d*abs(d)/1600) for d in (32,40,48,-32,-40,-48)},
      opposite=q('upper')['delta_v']/v,
      upper_controls={k:q('upper',k)['delta_v']/u for k in ('off','reverse','large')},
      upper_projections={k:q(k)['delta_v']/u for k in ('upperneutral','upperfree')})
 print(out)
 Path('summary.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':
 for arg in sys.argv[1:] or [*keys,'summary']:
  if arg=='summary':summary()
  else:study(arg)
