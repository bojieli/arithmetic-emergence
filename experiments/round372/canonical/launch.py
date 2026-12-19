import subprocess as sp,os,time,json
from pathlib import Path
for n,N,dt in [('main',440,.25),('free',440,.25),('half',440,.125),('wide',540,.25)]:
 for k in [0,10,15,6]:
  R=20;T=246
  name=f't{n}_20_{k}'
  args=[N,R,dt,T,1,1,int(n=='free'),1,1,.5,25,0,k/100,1]
  print(name,time.time(),flush=True)
  with open(name+'.dat','w') as o:sp.run(['./vary',*map(str,args)],stdout=o,check=True,timeout=max(1,float(os.environ['END'])-time.time()))
  Path(name+'.json').write_text(json.dumps(dict(name=name,N=N,R=R,T=T,k=k/100,args=args)))
