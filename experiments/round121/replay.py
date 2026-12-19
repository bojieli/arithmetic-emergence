import subprocess as sp,sys,hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parents[1]
tests=[('round116/discrete', 'sh', 'results'), ('round116/locality', 'run verify temporal', 'results temporal verification'), ('round116/match', 'run check certify', 'certificate checks results'), ('round117/arithmetic', 'sh', 'results timing'), ('round117/limit', 'run verify', 'checks results'), ('round117/packet', 'run', 'results'), ('round117/scaling', 'run', 'results'), ('round117/species', 'sh', 'equal spectrum'), ('round118/equal', 'sh', 'hessian limit proof resonance scan'), ('round118/field', 'test checkbranch scan verify', 'branches resonance results verification'), ('round118/finite', 'run verify', 'checks results'), ('round118/packet', 'run', 'precision results'), ('round119/affine', 'sh', 'results scaled'), ('round119/affinestability', 'sh', 'results'), ('round120/clock', 'run', 'results'), ('round120/clock25', 'run', 'results'), ('round120/gauge', 'run', 'results'), ('round120/lifted', 'sh', 'kernel results'), ('round120/source', 'run verify', 'gradient results'), ('round120/source/p25', 'run', 'results'), ('round121/slow', 'run', 'results'), ('round121/lift', 'sh', 'check results'), ('round121/precision', 'measure', 'results'), ('round121/audit', 'sh', 'cover results rows')]
tests.extend([('round122/ode','run','results'),('round122/moving','run','results'),('round122/pilot','sh','results noise'),('round122/infrared','sh','')])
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
 with ThreadPoolExecutor(4) as pool:
  for group in [tests[:8],tests[8:13]+tests[14:21], [tests[13]]+tests[21:]]:list(pool.map(verify,group))
