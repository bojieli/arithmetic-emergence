import subprocess as sp,sys,time,os,json
from pathlib import Path
for R in map(int,sys.argv[1:]):
 for d in [0,1,-1,3,2]:
  for k in [0,10,15,6]:
   N,T={16:(270,160),20:(340,246),28:(480,484)}[R]
   n=f'd{d}_{R}_{k}'
   args=[N,R,.25,T,1,1,0,1,1,.5,1.25*R,0,k/100,1,d]
   print(n,time.time(),flush=True)
   with open(n+'.dat','w') as o:sp.run(['./vary',*map(str,args)],stdout=o,check=True,timeout=max(1,float(os.environ['END'])-time.time()))
   Path(n+'.json').write_text(json.dumps(dict(name=n,N=N,R=R,T=T,k=k/100,d=d,args=args)))
