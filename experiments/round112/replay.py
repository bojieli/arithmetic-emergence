import subprocess as sp,sys,hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parents[1]
tests=[
 ('round106/geometry','sh','results'),
 ('round109/pair','run','results'),
 ('round109/composite','sh','results transfer leading'),
 ('round109/invariant','sh','records wide tiny results'),
 ('round110/axes','sh','clocks follow lift product proof ratio'),
 ('round110/marginal','run','results'),
 ('round110/flux','run check','results'),
 ('round111/dilation','run check','results'),
 ('round111/orbits','run','results'),
 ('round111/envelope','cell run','results cell'),
 ('round112/filter','run saturate','results saturation'),
 ('round114/edges','witness edge','results')]
def verify(test):
 d,scripts,outputs=test
 folder=root/d
 files=[folder/(x+'.json') for x in outputs.split()]
 refs=[hashlib.sha256(f.read_bytes()).hexdigest() for f in files]
 for step in scripts.split():
  cmd=['sh','replay.sh'] if step=='sh' else [sys.executable,step+'.py']
  sp.run(cmd,check=True,stdout=sp.DEVNULL,cwd=folder)
 for f,h in zip(files,refs):
  if hashlib.sha256(f.read_bytes()).hexdigest()!=h: raise ValueError(f)
 print(d,'verified',len(files),'outputs',flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(3) as pool:list(pool.map(verify,tests))
