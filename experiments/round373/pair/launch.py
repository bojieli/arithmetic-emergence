import subprocess as sp,os,time,json
from pathlib import Path
for n,N,dt,D in [('main',540,.25,160),('main',540,.25,128),('main',540,.25,192),('free',540,.25,160),('wide',660,.25,160),('half',540,.125,160)]:
 for left in [0,1,-1]:
  R=16;T=D+128
  name=f't{n}_{D}_{left}'
  args=[N,R,dt,T,1,0,int(n=='free'),1,0,0,20,0,0,1,D,left]
  print(name,time.time(),flush=True)
  with open(name+'.dat','w') as o:sp.run(['./vary',*map(str,args)],stdout=o,check=True,timeout=max(1,float(os.environ['END'])-time.time()))
  Path(name+'.json').write_text(json.dumps(dict(name=name,N=N,R=R,T=T,D=D,args=args)))
