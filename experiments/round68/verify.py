from pathlib import Path
import subprocess,tempfile,shutil,sys
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
 for key in ['matched','isolate']:
  q=Path(tmp)/key
  shutil.copytree(root/key,q,ignore=shutil.ignore_patterns('*.json'))
  for script in ['run']+(['criteria'] if key=='matched' else []):
   subprocess.run([sys.executable,script+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
  for f in ['results.json','criteria.json']:
   assert (q/f).read_bytes()==(root/key/f).read_bytes()
   print(key,f,'identical')

with tempfile.TemporaryDirectory() as tmp:
 folder=root/'precision'
 q=Path(tmp)/root.name/folder.name
 shutil.copytree(folder,q)
 for src in ['round67/autonomous']:shutil.copytree(root.parent/src,Path(tmp)/src)
 for script,out in [('run', 'results.json'), ('bounds', 'bounds.json'), ('summary', 'drift.json')]:
  (q/out).unlink()
  subprocess.run([sys.executable,script+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
  assert (q/out).read_bytes()==(folder/out).read_bytes(),out
  print(folder.name,out,'identical')
