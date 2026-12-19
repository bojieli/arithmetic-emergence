from pathlib import Path
from tempfile import TemporaryDirectory
import shutil,subprocess,sys
root=Path(__file__).resolve().parent
with TemporaryDirectory() as tmp:
 for study,steps in [('phase',['run','ratio','check','stop']),('aliases',['run'])]:
  dest=Path(tmp)/study
  shutil.copytree(root/study,dest,ignore=shutil.ignore_patterns('invalid','__pycache__'))
  for step in steps:
   f=dest/('results.json' if step=='run' else step+'.json')
   f.unlink()
   args=['--fresh'] if '--fresh' in sys.argv and study=='phase' and step in ('run','ratio') else []
   subprocess.run([sys.executable,step+'.py',*args],cwd=dest,check=True,stdout=subprocess.DEVNULL)
   assert f.read_bytes()==(root/study/f.name).read_bytes(),f
   print(study,step,'verified',flush=True)
