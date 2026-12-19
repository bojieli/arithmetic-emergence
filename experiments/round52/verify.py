"""Replay local analyses in isolated directories. No remote trajectories are launched."""
from pathlib import Path
import subprocess,sys,tempfile,shutil
base=Path(__file__).resolve().parent
jobs={'round48':'alias background','round49':'algebra boundary dimension direction distance instability light metric','round50':'failure null','round51':'equivalence metric mixture','round52':'selection lattice left universal clock mobile product'}
extras={'product':[('mechanism.py','fixed.json'),('mechanism.py','flat_dynamics.json')],'clock':[('replay.py','replay.json')],'alias':[('tangent_analysis.py','tangent_results.json')],'failure':[('replay.py','replay.json')]}
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp)
 for name in sys.argv[1:] or jobs[base.name].split():
  d=t/base.name/name
  shutil.copytree(base/name,d,ignore=shutil.ignore_patterns('__pycache__','holdout'))
  if name=='direction':
   f=t/'round47/carrier/baseline.txt';f.parent.mkdir(parents=True);shutil.copy(base.parent/'round47/carrier/baseline.txt',f)
  if name=='failure':shutil.copytree(base.parent/'round49/direction',t/'round49/direction')
  steps=[('run.py','results.json')]+extras.get(name,[])
  if name=='direction':steps=[('check.py','check.json'),('run.py screen','screen.json'),('run.py validation','validation.json'),('check_variance.py','variance.json'),('detector.py','detector.json')]
  for cmd,out in steps:
   (d/out).unlink(missing_ok=True)
   subprocess.run([sys.executable,*cmd.split()],cwd=d,stdout=subprocess.DEVNULL,check=True)
   assert (base/name/out).read_bytes()==(d/out).read_bytes(),(name,out)
   print(name,out,'identical',flush=True)
