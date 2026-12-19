import subprocess as sp,os,time,json
from pathlib import Path
for R,N,T in [(20,600,492),(16,450,316),(24,730,710)]:
 for k in [0,15,10,6]:
  if time.time()+{16:60,20:135,24:375}[R]>float(os.environ['END']):break
  name=f'tlong_{R}_{k}'
  args=[N,R,.25,T,1,1,0,1,1,.5,1.25*R,0,k/100,1]
  print(name,time.time(),flush=True)
  with open(name+'.dat','w') as o:sp.run(['./vary',*map(str,args)],stdout=o,check=True,timeout=max(1,float(os.environ['END'])-time.time()))
  Path(name+'.json').write_text(json.dumps(dict(name=name,N=N,R=R,T=T,k=k/100,args=args)))
