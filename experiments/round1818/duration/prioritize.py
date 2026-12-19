import subprocess,shlex
hosts=[('cloudml',0,4),('cloudml2',4,8),('cloudml4',12,8),('cloudml5',20,4)]
mapping={}
for x,y in [(15,1),(18,10),(21,2),(12,11)]:
 mapping[x]=y
 mapping[y]=x
code="""
from pathlib import Path
import os,signal,subprocess
for gpu,(old,new) in swap.items():
 f=Path(f'gpu{gpu}.pid')
 p=int(f.read_text())
 proc=Path('/proc')/str(p)
 prev=Path('/dev/shm/ae1816')
 waiting=Path('/proc')/(prev/f.name).read_text().strip()
 assert (waiting/'cwd').resolve()==prev
 assert (proc/'cwd').resolve()==Path.cwd()
 cmd=(proc/'cmdline').read_bytes().decode().split(chr(0))[:4]
 assert cmd[:3]==['python3','jobs.py',str(gpu)]
 if int(cmd[3])==new:continue
 assert int(cmd[3])==old and Path(f'gpu{gpu}.log').stat().st_size==0
 assert not (proc/'task'/str(p)/'children').read_text().strip()
 if apply:
  with open(f'gpu{gpu}.log','ab') as log:
   child=subprocess.Popen(['python3','jobs.py',str(gpu),str(new)],env=dict(os.environ,CUDA_CACHE_DISABLE='1'),stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
  os.kill(p,signal.SIGTERM)
  f.write_text(str(child.pid)+chr(10))
 print(gpu,old,new,apply,flush=True)
"""
for apply in [False,True]:
 for host,offset,n in hosts:
  swap={r-offset:(r,mapping[r]) for r in range(offset,offset+n) if r in mapping}
  script=f'{swap=};{apply=}\n'+code
  subprocess.run(['mier-connect','ssh',host,'--','cd /dev/shm/ae1818 && sha256sum -c freeze.sha256 --quiet && python3 -c '+shlex.quote(script)],check=True)
