from pathlib import Path
import subprocess as sp,sys,hashlib
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parents[1]
tests=[
('round104/clocks','run plane squared check_plane','results plane squared check_plane'),
('round105/moduli','run','results'),
('round106/mirror','run shear','results shear'),
('round106/unwrap','trial extra bound','results extra bounds'),
('round107/source','run bands','results bands'),
('round107/lapse','run longitudinal','results longitudinal'),
('round107/stability','run check','results check'),
('round107/arithmetic','run check hold decode','results check hold decode'),
('round108/charge','run','results'),
('round108/axial','run','results transitions'),
('round108/curvature','check','results')]
def test(t):
 d,scripts,outputs=t
 folder=root/d
 files=[folder/(x+'.json') for x in outputs.split()]
 refs=[hashlib.sha256(p.read_bytes()).hexdigest() for p in files]
 for script in scripts.split():
  sp.run([sys.executable,script+'.py'],cwd=folder,check=True,stdout=sp.DEVNULL)
 for p,h in zip(files,refs):
  if hashlib.sha256(p.read_bytes()).hexdigest()!=h:raise ValueError(p)
 print(d,'verified',len(files),'outputs',flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(3) as pool:list(pool.map(test,tests))
