"""Recompute reported statistics from the phase and spatial measurements."""
import tempfile,subprocess,sys,shutil
from pathlib import Path
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp);d=t/'round58/finite';d.mkdir(parents=True)
 shutil.copy(root.parent/'round58/finite/samples.txt',d)
 for name in ('volume','filter','geometry','ranging','directions'):
  p=t/'round59'/name
  shutil.copytree(root/name,p,ignore=shutil.ignore_patterns('results.json','__pycache__'))
  subprocess.run([sys.executable,'run.py'],cwd=p,check=True,stdout=subprocess.DEVNULL)
  assert (p/'results.json').read_bytes()==(root/name/'results.json').read_bytes()
  print(name,'identical')

  if name=='directions':
   for script in ['bounds','coherence','filter','pilot']:
    f=p/(script+'.json');f.unlink(missing_ok=True)
    subprocess.run([sys.executable,script+'.py'],cwd=p,check=True,stdout=subprocess.DEVNULL)
    assert f.read_bytes()==(root/name/f.name).read_bytes()
    print(name,script,'identical')
