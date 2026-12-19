import tempfile,sys,subprocess,shutil
from pathlib import Path
base=Path(__file__).resolve().parent
names={'round53':'rotation tilt response localized independent','round54':'late replica single vector'}
for key in sys.argv[1:] or names[base.name].split():
 with tempfile.TemporaryDirectory() as tmp:
  d=Path(tmp)/base.name/key
  shutil.copytree(base/key,d,ignore=shutil.ignore_patterns('__pycache__','tmp*'))
  if key=='single':shutil.copytree(base/'late',d.parent/'late')
  if key=='localized':
   m=Path(tmp)/'round52/mobile';m.mkdir(parents=True)
   shutil.copy(base.parent/'round52/mobile/primary.txt',m)
  jobs=[('run.py','results.json')]
  if key=='independent':jobs+=[('score_energy.py','energy_results.json'),('score_initial.py','initial_results.json')]
  for src,out in jobs:
   (d/out).unlink(missing_ok=True)
   subprocess.run([sys.executable,src],cwd=d,check=True,stdout=subprocess.DEVNULL)
   assert (base/key/out).read_bytes()==(d/out).read_bytes(),key
   print(key,out,'identical',flush=True)
