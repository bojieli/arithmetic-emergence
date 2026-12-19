from math import pi,cos,sin,log,fsum
from cmath import phase,exp
from functools import lru_cache
from pathlib import Path
import json
A=84.79318771573914
h=.2
K=.20890894205034952
def field(L,a,b,e=.25,rev=False,common=False,mask=3,twist=1,carrier=A):
 N=5*L if not L%2 else 10*L
 def loop(x,z):
  for op,steps in ([(1,b),(0,a),(-1,b),(2,a)] if rev else [(0,a),(1,b),(2,a),(-1,b)]):
   for _ in range(steps):
    if op==0:x=(x+1)%10
    elif op==2:x=(x-1)%10
    else:z=(z+op*twist*x)%5
  return z
 @lru_cache(None)
 def value(x,y,w,z):
  background=carrier*(-1 if (x+y+w)%2 else 1)
  z1=loop(x,z)
  z2=z1 if common else z
  c1=cos(2*pi*((4*w+z1*L)%(5*L))/(5*L)) if mask&1 else 0.
  c2=cos(2*pi*((3*w+2*z2*L)%(5*L))/(5*L)) if mask&2 else 0.
  return background+e*(c1+c2)
 def step(x,y,w,z):
  u=value(x,y,w,z)
  acc=u*(.1*log(max(u*u,1.e-100))-1)
  for d,k in [(1,K),(5,1)]:
   for j in [-d,d]:
    acc+=k*((value((x+j)%10,y,w,z)-u)+(value(x,(y+j)%10,w,(z+j*twist*x)%5)-u)+(value(x,y,(w+j)%N,z)-u))
  return u+h*h*acc
 return [[step(3,y,w,z) for y in [0,1] for z in range(5)] for w in range(N)]
@lru_cache(None)
def kernel(L,k):
 return tuple(exp(-2j*pi*k*j/L) for j in range(L))
def observe(data,L,digits):
 u=[fsum(v if digits is None else [round(x,digits) for x in v])/len(v) for v in data]
 for s in range(len(u)):
  r=(u+u)[s:s+L]
  z,t=(2*sum(x*y for x,y in zip(r,kernel(L,k)))/L for k in (1,2))
  measured=phase(-z*z*t.conjugate())
  result=(2*round(5*measured/(2*pi)))%5 if min(abs(z),abs(t))>1e-10 else None
  yield result,measured,abs(z),abs(t)
def score(L,e=.25,precision=(None,),**config):
 data={(a,b):field(L,a,b,e,**config) for a in range(5) for b in range(5)}
 rows=[]
 for digits in precision:
  expected=h*h*e**3/(40*A*A)
  err=dev=total=correct=silent=0
  mag_min=1e10;mag_max=0
  phases=[];accuracy=0;blank=config.get('mask',3)!=3
  for (a,b),f in data.items():
   p=0 if config.get('common') or config.get('twist')==0 else ((-1 if config.get('rev') else 1)*a*b)%5
   before=total-correct
   for ix,(pred,angle,m,n) in enumerate(observe(f,L,digits)):
    if ix==0:phases.append([a,b,p,pred,angle,m,n])
    total+=1;correct+=pred==(None if blank else p);silent+=pred is None
    err=max(err,abs(phase(exp(1j*(angle-6*pi*p/5)))))
    dev=max(dev,abs(m/expected-1),abs(n/expected-1))
    mag_min=min(mag_min,m,n);mag_max=max(mag_max,m,n)
   accuracy+=before==total-correct
  z=dict(L=L,e=e,config=config,digits=digits,total=total,correct=correct,all_positions=accuracy,abstain=silent,phase=err,max_rel=dev,minimum=mag_min,maximum=mag_max,samples=phases)
  print(L,e,config,digits,correct,total,accuracy,silent,'%.4g %.4g %.4g %.4g'%(err,dev,mag_min,mag_max),flush=True)
  rows.append(z)
 return rows
if __name__=='__main__':
 out=[]
 for L in [6,7,8,11,17,24,36]:out+=score(L,precision=[None,12,11,10,9,8,7,6])
 for L in [8,17]:
  for c in [dict(rev=True),dict(common=True),dict(mask=1),dict(mask=2),dict(twist=0)]:out+=score(L,**c)
  for e in [.025,.125,.5,1,2,4,8]:out+=score(L,e)
 for L in [4,6,7,8,11,17,24,36]:out+=score(L,carrier=0)
 out+=score(4)
 Path('results.json').write_text(json.dumps(out,indent=1))
