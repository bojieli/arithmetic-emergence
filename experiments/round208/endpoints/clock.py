from math import sin,cos,pi,sqrt,log,fsum
from cmath import exp
from pathlib import Path
import json,sys
K=.20890894205034952
eta=1+.04*(-.8+.2*log(84.79318771573914))
inv=.25*(1+2/eta+1/eta**2)
a2=.5*(1+eta**2)*inv
a3=.5*(1+eta**3)*inv
c=sqrt(a2*(1+K));g=.032
T=40/c;events=[40.,40+T,40+2*T]
def state(r):
 u=[1.]*5
 diag=[cos(2*pi*r*x/5) for x in range(5)]
 for _ in range(200):
  w=[u[j-1]+u[(j+1)%5]+(4+2*diag[j])*u[j] for j in range(5)]
  u=[x/w[0] for x in w]
 m=[K*.25*((v-u[j-1])**2+(v-u[(j+1)%5])**2+4*(1-diag[j])*v*v) for j,v in enumerate(u)]
 return u,m,sqrt(a2*K*(8-w[0])),diag
def fields(d):
 m=state(1)[1]
 hats=[sum(v*cos(2*pi*j*x/5) for x,v in enumerate(m))/5 for j in range(3)]
 data=[list(map(float,s.split())) for s in Path(f's{d}.dat').read_text().splitlines()]
 assert len(data)==240*d+1
 mean=[[hats[0]*r[1]]*5 for r in data]
 full=[[sum((2 if j else 1)*hats[j]*r[j+1]*cos(2*pi*j*x/5) for j in range(3)) for x in range(5)] for r in data]
 return dict(zero=[[0.]*5]*len(data),uniform=[[.003]*5]*len(data),mean=mean,full=full)
def clock(cell,d,r,ell):
 u,m,w,diag=state(r)
 norm=sum(v*v for v in u)
 def project(q):return sum(x*y for x,y in zip(u,q))/norm
 def force(field):
  s=field[ell:]+field[:ell]
  val=[]
  for i,b in enumerate(s):
   j=(i+1)%5
   val.append(a3*K*((b+s[i-1])*(u[i]-u[i-1])+(b+s[j])*(u[i]-u[j])+4*b*(1-diag[i])*u[i]))
  return val,sum(x*y for x,y in zip(m,s))/sum(m)
 vals=[force(t) for t in cell]
 def derivative(x,y,t,f):
  z=exp(-1j*w*t)
  return y,[z*f[i]-a2*K*((4-2*diag[i])*q-x[i-1]-x[(i+1)%5]) for i,q in enumerate(x)]
 def add(x,y,h):return [u+h*v for u,v in zip(x,y)]
 def lerp(x,y,f):return [p+f*(q-p) for p,q in zip(x,y)]
 q=[0j]*5;p=[0j]*5;idx=0;dt=.5/d
 times=[]
 for i,((f,s),(b,v)) in enumerate(zip(vals,vals[1:])):
  t=i*dt
  stop=(i+1)*dt
  part=[events[idx],stop] if t<events[idx]<stop else [stop]
  for end in part:
   h=end-t
   fl=lerp(f,b,(t-i*dt)/dt);fm=lerp(f,b,(t+h*.5-i*dt)/dt);fr=lerp(f,b,(end-i*dt)/dt)
   q1,p1=derivative(q,p,t,fl)
   q2,p2=derivative(add(q,q1,h*.5),add(p,p1,h*.5),t+.5*h,fm)
   q3,p3=derivative(add(q,q2,h*.5),add(p,p2,h*.5),t+.5*h,fm)
   q4,p4=derivative(add(q,q3,h),add(p,p3,h),end,fr)
   q=[a+h*(u1+2*u2+2*u3+u4)/6 for a,u1,u2,u3,u4 in zip(q,q1,q2,q3,q4)]
   p=[a+h*(u1+2*u2+2*u3+u4)/6 for a,u1,u2,u3,u4 in zip(p,p1,p2,p3,p4)]
   t=end
   if end!=events[idx]:continue
   z=exp(1j*w*t)
   pos=-g*g/w*(z*(project(q)+1j*project(p)/w)/2).imag
   raw=-g*g/w*(z*project(q)).imag
   def integral(osc):
    def term(t0,val):return val*(1-cos(2*w*(t-t0)) if osc else 1.)
    total=fsum(.5*dt*(term(j*dt,vals[j][1])+term((j+1)*dt,vals[j+1][1])) for j in range(i))
    total+=.5*(t-i*dt)*(term(i*dt,s)+term(t,s+(v-s)*(t-i*dt)/dt))
    return -g*g*(a3/a2)*total
   times.append(dict(pos=pos,raw=raw,predicted=integral(False),raw_predicted=integral(True),rate=-g*g*(a3/a2)*(s+(v-s)*(t-i*dt)/dt)))
   idx+=1
   if idx==3:
    x,y,z=times
    return dict(times=times,one={k:y[k]-x[k] for k in x if k!='rate'},two={k:.5*(z[k]-x[k]) for k in x if k!='rate'},local=.5*(z['pos']-x['pos'])-T*x['rate'])
 raise ValueError('missed endpoint')
def study(d):
 out={}
 for case,cell in fields(d).items():
  obs={f'{r}/{j}':clock(cell,d,r,j) for r in (1,2) for j in (range(5) if case=='full' else [0])}
  stats={}
  for tag in ['one','two']:
   pred=[v[tag]['predicted'] for v in obs.values()]
   measured=[v[tag]['pos'] for v in obs.values()]
   raw=[v[tag]['raw'] for v in obs.values()]
   errors=[abs(v[tag][k]-v[tag][p]) for v in obs.values() for k,p in [('pos','predicted'),('raw','raw_predicted')]]
   stats[tag]=dict(mean=sum(pred)/len(pred),spread=max(pred)-min(pred),measured_spread=max(measured)-min(measured),raw_spread=max(raw)-min(raw),
      agreement=max(errors)/max(1e-30,max(map(abs,pred))),difference=obs['1/0'][tag]['predicted']-obs['2/0'][tag]['predicted'])
  z=obs['1/0'];r=obs['2/0']
  stats['mixed']=r['times'][1]['pos']-z['times'][0]['pos']
  stats['unsynced_offset']=stats['mixed']-r['one']['pos']
  stats['clock1_local']=z['local']
  out[case]=dict(values=obs,stats=stats)
  print(d,case,stats['one'],stats['two']['mean'],stats['two']['agreement'])
 Path(f'clocks{d}.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':
 for d in sys.argv[1:] or [5,10,20]:study(int(d))
