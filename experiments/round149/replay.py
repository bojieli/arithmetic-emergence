import subprocess as sp,sys,hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parents[1]
chains=['146/background 147/spectrum 147/agreement 149/rejection','148/geometry 131/packet/echo','146/focus 148/age 149/competition','149/speed 150/transfer']
def verify(chain):
 for job in chain.split():
  d=root/('round'+job)
  sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
  saved={p:sha(p)for p in d.glob('*.json')}
  full='--full'in sys.argv or job in ['148/geometry','146/focus']
  if job=='131/packet/echo':
   for n in (['chirp','compute','run'] if full else ['chirp','run']):sp.run([sys.executable,n+'.py'],cwd=d,check=True,stdout=sp.DEVNULL)
   sp.run(['shasum','-a','256','-c','replay.sha256'],cwd=d,check=True,stdout=sp.DEVNULL)
  else:
   for f in d.glob('*.sh'):f.chmod(0o755)
   opt=[] if full else ['scores' if job=='149/rejection' else '--score']
   sp.run(['sh','replay.sh',*opt],cwd=d,check=True,stdout=sp.DEVNULL)
  for f,h in saved.items():assert sha(f)==h,f
  print(job,'fresh' if full else 'from saved data',len(saved),'JSON hashes and script assertions passed',flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(4)as p:list(p.map(verify,chains))
