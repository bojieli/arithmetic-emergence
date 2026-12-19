import subprocess as sp,sys,time,os,json
from pathlib import Path
for d,h in [(0,-1),(0,.5),(0,0),(0,-.5),(-1,.5),(2,.5)]:
 for k in [0,10,15]:
  N,R,T=440,20,246
  n=f't{d}_{int(h*10)}_{k}'
  args=[N,R,.25,T,1,1,0,1,1,.5,1.25*R,0,k/100,1,d,h]
  print(n,time.time(),flush=True)
  with open(n+'.dat','w') as o:sp.run(['./vary',*map(str,args)],stdout=o,check=True,timeout=max(1,float(os.environ['END'])-time.time()))
  Path(n+'.json').write_text(json.dumps(dict(name=n,N=N,R=R,T=T,k=k/100,d=d,h=h,args=args)))
