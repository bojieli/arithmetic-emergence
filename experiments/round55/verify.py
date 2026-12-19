"""Offline replay of checkpoint calculations and measurement analysis only."""
from pathlib import Path
import shutil,sys,tempfile,subprocess
base=Path(__file__).resolve().parent
extra={'passage':'local verify','robust':'certify cancel','aperture':'summarize','radiation':'whole','radiation/long':'whole','vectorread':'mechanism'}
outputs={'run':'results','summarize':'individual','verify':'checks','local':'local','whole':'whole','mechanism':'mechanism'}
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp)/'round55'
 m=Path(tmp)/'round52/mobile';m.mkdir(parents=True)
 shutil.copy(base.parent/'round52/mobile/primary.txt',m)
 shutil.copytree(base,d,ignore=shutil.ignore_patterns('__pycache__','tmp*','*.part'))
 for name in sys.argv[1:] or 'robust contrast aperture probe radiation radiation/long vectorread passage'.split():
  for script in ['run']+extra.get(name,'').split():
   folder=d/name
   if script in outputs:
    f=folder/(outputs[script]+'.json');f.unlink(missing_ok=True)
   subprocess.run([sys.executable,script+'.py'],cwd=folder,check=True,stdout=subprocess.DEVNULL)
   if script in outputs:
    assert f.read_bytes()==(base/name/f.name).read_bytes(),(name,script)
    print(name,f.name,'identical',flush=True)
   else:print(name,script,'ran successfully',flush=True)
