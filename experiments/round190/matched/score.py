from config import *
from array import array
from cmath import phase
from math import fsum
def summarize(key):
 n,d,g,T,a,b=params(key)
 steps=40*d
 trials_here=trials(key,actual=True)
 logs=[tuple(map(float,l.split()[1:])) for l in Path(key+'.log').read_text().splitlines() if l.startswith('trial ')]
 assert logs==[row[:5]+row[7:] for _,row in trials_here]
 def rowdata(f):
  v=array('d');v.fromfile(f,(steps+3)*12)
  if sys.byteorder!='little':v.byteswap()
  return [v[i*12:i*12+12] for i in range(steps+3)]
 def at(x):
  return dict(Q=x[0],X=x[1]/x[0],V=x[2]/x[0],abs_over_signed=x[3]/x[0],B=x[4]/x[0],G=x[5]/x[0],
        Z=[x[6],x[7]],outside=x[8]/x[3],norm=x[9],P2=x[10],P4=x[11],J=x[2])
 def momentum(x,y):
  out={}
  for name,k in (('two',0),('four',6)):
   data=[]
   for i in range(k,k+3):
    delta=.5*fsum(z[steps][i]-z[0][i] for z in (x,y))
    force=.5*fsum(z[t][i+3] for z in (x,y) for t in range(steps))
    data.append([delta,force])
   out[name]=data
  return out
 raw={}
 with open(key+'.bin','rb') as f:
  for label,row in trials_here[::2]:
   x=rowdata(f);y=rowdata(f)
   q0,q1=map(at,y[-2:])
   z=complex(*q1['Z'])/complex(*q0['Z'])
   raw.setdefault(label,{})[row[1]]=dict(start=q0,end=q1,charge_drift=q1['Q']/q0['Q']-1,
         dx=q1['X']-q0['X'],dv=q1['V']-q0['V'],z=[z.real,z.imag],
         speed_error=q0['V']-row[-1],momentum=momentum(x,y) if d==1 else {})
  assert not f.read()
 out={}
 for label,modes in raw.items():
  free=modes[0]
  out[label]={}
  for m in modes:
   r=modes[m]
   if m==0:continue
   s=dict(dv=r['dv']-free['dv'],dx=r['dx']-free['dx'],lag=-phase(complex(*r['z'])/complex(*free['z'])),
      initial_velocity_shift=r['start']['V']-free['start']['V'],free_velocity_error=free['speed_error'],
      charge_drift=r['charge_drift'],initial_gradient=r['start']['G'],final_gradient=r['end']['G'],
      retained=abs(complex(*r['z'])),free_dv=free['dv'],outside=r['end']['outside'])
   if d==1:
    for stride in ('two','four'):
     delta,force=zip(*[[a-b for a,b in zip(z,w)] for z,w in zip(r['momentum'][stride],free['momentum'][stride])])
     scale=abs(delta[-1]) if label.startswith('2/') else max(map(abs,delta))
     scale=max(1.e-30,scale)
     s[stride]=dict(impulses=delta,integrated=force,closure=max(abs(a-b) for a,b in zip(delta,force))/scale,
           total=sum(delta)/scale)
   out[label][['free','intact','neutral','charged','uniform'][m]]=s
 Path(key+'-raw.json').write_text(json.dumps(raw,indent=1))
 Path(key+'.json').write_text(json.dumps(out,indent=1))
 for n,row in out.items():
  t=row['intact'];print(key,n,'dv %.6g Qd %.3g lag %.4g freeerr %.2g'%(t['dv'],t['charge_drift'],t['lag'],t['free_velocity_error']),
        'neutral %.6g'%row['neutral']['dv'] if 'neutral' in row else '')
 return out
if __name__=='__main__':
 for arg in sys.argv[1:] or keys:summarize(arg)
