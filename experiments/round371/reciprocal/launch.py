import subprocess as sp,sys,time,os,json
from pathlib import Path
for family,N,dt,T in [('base',440,.25,246),('half',440,.125,246),('wide',540,.25,246)]:
 for h in ([-1,.5,0] if family=='base' else [-1]):
  for k in [0,10,15]:
   R=20
   n=f'v{family}_{int(h*10)}_{k}'
   args=[N,R,dt,T,1,1,0,1,1,.5,1.25*R,0,k/100,1,h]
   print(n,time.time(),flush=True)
   with open(n+'.dat','w') as o:sp.run(['./vary',*map(str,args)],stdout=o,check=True,timeout=max(1,float(os.environ['END'])-time.time()))
   Path(n+'.json').write_text(json.dumps(dict(name=n,N=N,R=R,T=T,k=k/100,h=h,args=args)))
