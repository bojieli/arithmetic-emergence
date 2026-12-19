from pathlib import Path
from math import fsum,sqrt
import json
def study(d,w):
 data=list(zip(*(tuple(map(float,s.split())) for s in Path(f's{d}-{w}.dat').read_text().splitlines())))
 T,u,z,j,m,ref=data
 assert len(T)==120*d+1
 dt=.5/d
 j0=max(range(len(u)),key=u.__getitem__)
 peak=T[j0]+.5*dt*(u[j0-1]-u[j0+1])/(u[j0-1]-2*u[j0]+u[j0+1])
 ids=[k for k,t in enumerate(T) if abs(t-peak)<5+dt]
 weights=[max(0,min(T[k]+dt/2,peak+5)-max(T[k]-dt/2,peak-5)) for k in ids]
 def dot(x,y):return fsum(r*s*t for r,s,t in zip(x,y,weights))
 def norm(x):return sqrt(dot(x,x))
 grad=[(u[k+1]-u[k-1])/(2*dt) for k in ids]
 y=[u[k] for k in ids]
 eta=dot(y,grad)/dot(y,y)
 b=[v-eta*r for v,r in zip(grad,y)]
 def score(x):
  v=[.032**2*x[k] for k in ids]
  shift=-dot(v,b)/dot(b,b)
  gain=(dot(v,y)+shift*dot(y,grad))/dot(y,y)
  return dict(delay=shift,gain=gain,time_fraction=abs(shift)*norm(b)/norm(v),
    residual=norm([a-b*gain+c*shift for a,b,c in zip(v,y,grad)])/norm(v))
 row=dict(peak=peak,max_free=max(abs(a-b) for a,b in zip(u,ref)),
    feedback=score(z),saturation=score(j),mean_only=score(m),
    base=score([a+b for a,b in zip(z,j)]),tanh=score([a+2*b/3 for a,b in zip(z,j)]),
    base_mean=score([a+b for a,b in zip(z,m)]))
 row['missed_fraction']=1-row['mean_only']['delay']/row['saturation']['delay']
 print(d,w,*[round(row[k]['delay']*1e6,6) for k in ('feedback','saturation','base','tanh','base_mean')],row['max_free'])
 return row
def compare(data):
 slab=json.loads(Path('slab.json').read_text())
 out={}
 for d,rec in slab.items():
  f,s=rec['feedback']['delay'],rec['saturation']['delay']
  v=rec['direct']['delay']
  target=dict(feedback=f,saturation=s,base=f+s,tanh=f+2*s/3)
  out[d]=dict(components={k:r/data[k]['delay']-1 for k,r in target.items()},
    with_direct={k:(r+v)/data[k]['delay']-1 for k,r in target.items() if k in ('base','tanh')},
    signal=rec['measured']['delay']/data['base']['delay']-1 if 'measured' in rec else None)
 return out
if __name__=='__main__':
 data={d:{w:study(d,w) for w in [2,3,4]} for d in (10,20,40)}
 levels={w:{k:data[20][w][k]['delay']/data[40][w][k]['delay']-1 for k in ('feedback','saturation','base','tanh')} for w in (2,3,4)}
 comp=compare(data[40][3]);print(levels,comp['32'])
 Path('results.json').write_text(json.dumps(dict(records=data,comparison=comp,step=levels),indent=1))
