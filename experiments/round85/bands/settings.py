from polar import *
import launch
def settings():
 out=[]
 for tag in ('primary','offset','volume'):
  for v in ([.68,.58,.73] if tag=='primary' else [.68]):
   for s in ([9.5,6.5,12.5] if tag=='primary' else [9.5]):
    for r in (1,2):
     for branch in ('low','high'):
      a,b=(.02,.185) if branch=='low' else (.195,.45)
      for _ in range(32):
       q=(a+b)/2
       if (design(r,q)['speed']<v)==(branch=='low'):a=q
       else:b=q
      assert abs(design(r,q)['speed']-v)<1.e-7
      out.append(dict(cases()[0],**dict(design(r,q),width=s,index=len(out),target=v,branch=branch,tag=tag,m=600 if tag=='volume' else 500,ramp=1200 if tag=='volume' else 1000,bx=90 if tag=='offset' else 60)))
 return out
def vacuum(c,generate=False):
 q=c['q'];attempts=[]
 for repeat in range(5):
  i=c['index']*10+repeat
  config=dict(c,i=i,**design(c['r'],q))
  if generate:launch.run(config)
  data=load(i);speed=slope([v[10] for v in data])
  attempts.append(dict(i=i,q=q,speed=speed))
  dv=c['target']-speed
  if abs(dv)<=.0002 or repeat==4:return config,attempts
  if not repeat:
   derivative=(design(c['r'],q+.0001)['speed']-design(c['r'],q-.0001)['speed'])/.0002
  else:
   prev=attempts[-2]
   derivative=(speed-prev['speed'])/(q-prev['q'])
  q+=dv/derivative
  assert .02<q<.19 if c['branch']=='low' else .19<q<.48
def measure(config,nonlinear=False,generate=False):
 first=config['index']*10
 ids=[first+7,first+8,first+9] if nonlinear else [config['i'],first+5,first+6]
 for i,j in zip(ids,[0,10,-10]):
  if generate:launch.run(dict(config,i=i,j=j))
 return ids
def check():
 for line in Path('protocol.sha256').read_text().splitlines():
  h,p=line.split();assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h,p
def acquire():
 check()
 code=launch.remote
 launch.remote=code.replace(Path('force.cu').read_text(),Path('bands.cu').read_text())
 allcases=settings()
 for c in allcases:
  config,a=vacuum(c,True)
  print('vacuum',c['index'],a,flush=True)
  measure(config,False,True)
 launch.remote=code
 for c in allcases[:4]:
  config,a=vacuum(c)
  measure(config,True,True)
if __name__=='__main__':acquire()
