from pathlib import Path
import subprocess as sp,sys,hashlib
from concurrent.futures import ThreadPoolExecutor
base=Path(__file__).resolve().parents[1]
chains=['131/travel','129/boost 130/transverse','130/stress 130/constraint','129/active 129/time 130/exchange 131/mean','129/joint 131/hidden 132/tides 132/local']
py={'129/active':'run gradient velocities','131/mean':'run'}
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def verify(chain):
 for job in chain.split():
  d=base/('round'+job)
  saved={f:sha(f) for f in d.glob('*.json')}
  if job in py:
   for x in py[job].split():sp.run([sys.executable,x+'.py'],check=True,cwd=d,stdout=sp.DEVNULL)
  else:sp.run(['sh','replay.sh']+(['--fresh']if job in ['129/joint','131/hidden','132/local'] else []),check=True,cwd=d,stdout=sp.DEVNULL)
  for f,h in saved.items():
   if sha(f)!=h:raise ValueError(f)
  print(job,'passed',len(saved),'JSON checks plus script assertions',flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(4) as pool:list(pool.map(verify,chains))
