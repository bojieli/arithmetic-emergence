import subprocess as sp, tempfile, gzip, json
from pathlib import Path
jobs=[]
def shell(key,mode='sync',N=1,R=4800,h=.5,D=2200,wall=0):
 jobs.append((key,[mode,N,R,h,4000+D,.5,wall,0,D,2400,4000]))
shell('sync')
for key in ['lag','still','rev']:shell(key,key)
for N in [.25,.5,0]:shell('n'+str(N),N=N)
shell('near',D=1200)
shell('box',R=2400)
shell('wall',R=2400,wall=1)
shell('fine',h=.25)
for mode in ['stat','breathe']:
 for h in [.5,.25,.125]:
  jobs.append((mode+str(h),[mode,1,1800,h,1500,.5,0,0,600,100,900]))
with tempfile.TemporaryDirectory() as d:
 exe=d+'/solver';sp.run(['c++','-O3','-std=c++17','solver.cpp','-o',exe],check=True)
 for key,args in jobs:
  raw=sp.check_output([exe,*map(str,args)])
  Path(key+'.gz').write_bytes(gzip.compress(json.dumps(args).encode()+b'\n'+raw,mtime=0))
  print(key,flush=True)
