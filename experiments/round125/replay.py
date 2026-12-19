from pathlib import Path
import subprocess as sp,sys,hashlib
from concurrent.futures import ThreadPoolExecutor
base=Path(__file__).resolve().parents[1]
chains=['125/dilute 126/dynamic 126/matched 126/scale','124/local','123/selection 125/blind','124/current 124/regulated 124/regulatedclock','125/time 126/time','125/active 125/variational 125/dimension','125/joint 126/joint']
py={'124/current':'run check','124/regulatedclock':'run check','125/active':'run','126/scale':'run sensitivity launch','126/matched':'run'}
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def verify(chain):
 for job in chain.split():
  d=base/('round'+job)
  saved={f:sha(f) for f in d.glob('*.json')}
  if job in py:
   for x in py[job].split():sp.run([sys.executable,x+'.py'],check=True,cwd=d,stdout=sp.DEVNULL)
  else:sp.run(['sh','replay.sh']+(['--fresh']if job.endswith('/joint') or job=='124/regulated' else []),check=True,cwd=d,stdout=sp.DEVNULL)
  for f,h in saved.items():
   if sha(f)!=h:raise ValueError(f)
  print(job,'passed',len(saved),'JSON checks plus script assertions',flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(5) as pool:list(pool.map(verify,chains))
