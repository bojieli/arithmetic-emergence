import subprocess as sp,os,time,json
from pathlib import Path
for D in [160,128]:
 for right,left in [(1,0),(0,1),(1,1),(0,-1),(1,-1)]:
  if time.time()+70>float(os.environ['END']):break
  name=f't{D}_{right}_{left}'
  args=[540,16,.25,D+128,1,0,0,right,0,0,20,0,0,1,D,left]
  print(name,time.time(),flush=True)
  with open(name+'.dat','w') as o:sp.run(['./vary',*map(str,args)],stdout=o,check=True,timeout=max(1,float(os.environ['END'])-time.time()))
  Path(name+'.json').write_text(json.dumps(dict(name=name,D=D,args=args)))
