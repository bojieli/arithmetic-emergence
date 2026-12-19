from polar import *
import launch
def qtarget(v,r,branch):
 lo,hi=(.02,.18) if branch=='L' else (.2,.5)
 for _ in range(32):
  q=(lo+hi)/2
  if (design(r,q)['speed']<v)==(branch=='L'):lo=q
  else:hi=q
 assert abs(design(r,q)['speed']-v)<1e-6
 return q
def settings():
 out=[]
 def add(v,s,b,name,**changes):
  for pair in ('HL','LH'):
   c=dict(cases()[0],target=v,width=s,bx=int(5*b),pair=pair,name=name,index=len(out),amp=.075,strength=8)
   c.update(changes);out.append(c)
 for v in [.49,.56]:
  for s in [8.5,11.5]:
   for b in [10,16]:add(v,s,b,'primary')
 add(.49,8.5,10,'weak',amp=.015)
 add(.49,8.5,10,'strong',amp=.375)
 add(.49,8.5,10,'large',m=600,ramp=1200)
 add(.49,8.5,10,'half',strength=4)
 return out
def read(c):
 rows=[list(map(float,x.split())) for x in Path("raw%d.txt"%c['i']).read_text().splitlines()]
 assert len(rows)==41 and all(len(row)==34 and row[0]==c['i'] and row[1]==i*8 and all(map(isfinite,row)) for i,row in enumerate(rows))
 out=[]
 for j in (2,18):
  data=list(zip(*(row[j:j+16] for row in rows)))
  def z(i):return [complex(x,y) for x,y in zip(data[i],data[i+1])]
  def center(i):return [cmath.phase(v)*.2*c['m']/tau for v in z(i)]
  def normalized(i):return [x/y for x,y in zip(data[i],data[0])]
  out.append(dict(A=data[0],x=center(1),w=center(3),P2=normalized(5),Gw=normalized(6),Gx=normalized(7),wide=z(8),dwide=z(10),thin=z(12),dthin=z(14)))
 return out
def get(s,generate=False):
 attempts=[]
 q=[qtarget(s['target'],k+1,p) for k,p in enumerate(s['pair'])]
 for step in range(5):
  a,b=(design(r,t) for r,t in enumerate(q,1))
  c=dict(s,**a,q2=b['q'],v2=b['speed'],previous2=b['previous'],cell2=b['cell'],i=s['index']*10+step)
  if generate:launch.run(c)
  ref=read(c)
  v=[slope(y['w']) for y in ref]
  attempts.append(dict(i=c['i'],q=list(q),v=v))
  if max(abs(x-s['target']) for x in v)<=.00025 or step==4:break
  for i,x in enumerate(q):
   if abs(v[i]-s['target'])<=.00025:continue
   if step and abs(attempts[-2]['q'][i]-x)>1.e-11:
    derivative=(v[i]-attempts[-2]['v'][i])/(x-attempts[-2]['q'][i])
   else:derivative=(design(i+1,x+.0001)['speed']-design(i+1,x-.0001)['speed'])/.0002
   q[i]+=(s['target']-v[i])/derivative
   assert .02<q[i]<.19 if s['pair'][i]=='L' else .2<q[i]<.5
 if generate:print(c['index'],attempts,flush=True)
 trial=[ref]
 for sign in (1,-1):
  d=dict(c,i=s['index']*10+(5 if sign==1 else 6),j=sign*c['strength'])
  if generate:launch.run(d)
  trial.append(read(d))
 return c,attempts,trial
if __name__=='__main__':
 verify()
 for s in settings():get(s,True)
