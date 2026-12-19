from pathlib import Path
import subprocess,hashlib,sys
from concurrent.futures import ThreadPoolExecutor
base=Path(__file__).resolve().parents[1]
jobs=['127/shape','127/residual','127/intrinsic','128/composite','128/boost','128/control']
def run(job):
 d=base/('round'+job)
 saved={p:hashlib.sha256(p.read_bytes()).digest() for p in d.glob('*.json')}
 cmd=[['sh','replay.sh']] if (d/'replay.sh').exists() else [[sys.executable,f+'.py']for f in (['run','assess'] if job.endswith('residual')else ['run'])]
 for x in cmd:subprocess.run(x,cwd=d,check=True,stdout=subprocess.DEVNULL)
 for p,h in saved.items():
  if h!=hashlib.sha256(p.read_bytes()).digest():raise ValueError(p)
 print(job,'passed',flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(4)as pool:list(pool.map(run,jobs))
