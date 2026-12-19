from array import array
from pathlib import Path
from cmath import exp
from math import pi,cos,tan
import sys,json
h=.19671567867310397
rot=[exp(-2j*pi*i/5) for i in range(5)]
weights=[cos(2*pi*(i%5)/5)*rot[(i//50)%5]/500 for i in range(500)]
def decide(seq):
 previous=None
 for t,p in enumerate(seq):
  candidate=None
  for i,c in enumerate(rot):
   u=p*c
   if abs(u.real)>1e-8 and abs(u.imag)<tan(pi/20)*abs(u.real):
    candidate=i
    break
  if candidate!=None and previous==candidate:return t,candidate
  previous=candidate
 return None,None

def acquire(file):
 u=array('d')
 with open(file,'rb') as f:
  u.fromfile(f,288*34*502)
  assert not f.read()
 if sys.byteorder!='little':u.byteswap()
 return u

def check(d):
 data=acquire(f'{d}.bin')
 reference=acquire('../../round102/trigger/400.bin') if d==5 else None
 log=[list(map(int,l.split()[1:])) for l in Path(f'{d}.log').read_text().splitlines() if l.startswith('run ')]
 assert len(log)==288
 m=d//5
 peak=mixed=before=0
 outcomes=[]
 for i,record in enumerate(log):
  phase=i//36
  a,b=i//6%6-1,i%6-1
  assert record==[0,phase,100,a,b,0]
  def frame(a,b,t):
   j=((36*phase+6*(a+1)+b+1)*34+t)*502
   return data[j:j+500]
  seq=[]
  for t in range(34):
   q=[round(x*16777216.)/16777216. for x in frame(a,b,t)]
   if reference is not None:
    j=(i*34+t)*502
    assert q==reference[j:j+500].tolist()
   seq.append(sum(v*w for v,w in zip(q,weights)))
  t,code=decide(seq)
  lag=t-9-phase if t!=None else None
  active=min(a,b)>=0
  outcomes.append(dict(phase=phase,a=a,b=b,active=active,lag=lag,code=code,correct=active and code==a*b%5))
  if not active:continue
  arrival=9+phase+m
  for k in range(arrival):
   assert frame(a,b,k)==frame(-1,b,k) and frame(a,-1,k)==frame(-1,-1,k)
   before+=500
  for l,(ab,ob,ao,oo) in enumerate(zip(*(frame(v,w,arrival) for v,w in [(a,b),(-1,b),(a,-1),(-1,-1)]))):
   x,y=l//5%10-5,5*(l//50-5)
   predicted=.8*(-1)**(x+y+d)*cos(2*pi*((5*a*x+y)%25)/25)*h**(2*m)
   peak=max(peak,abs(ab-ob-predicted),abs(ao-oo-predicted))
   mixed=max(mixed,abs((ab-ob)-(ao-oo)))
 assert peak<1e-11 and mixed<1e-11
 lags=[e['lag'] for e in outcomes if e['lag']!=None]
 summary=dict(d=d,m=m,before=before,residual=peak,mixed=mixed,hits=sum(e['correct'] for e in outcomes),abstain=sum(e['active'] and e['code']==None for e in outcomes),false=sum(not e['active'] and e['code']!=None for e in outcomes),early=sum(l<m+2 for l in lags),first=min(lags,default=None),last=max(lags,default=None))
 print(summary,flush=True)
 return dict(summary=summary,trials=outcomes)
Path('results.json').write_text(json.dumps([check(d) for d in (5,10,20,40)],indent=1))
