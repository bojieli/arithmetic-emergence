from pathlib import Path
import subprocess,sys,tempfile,shutil
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as temp:
 d=Path(temp)
 shutil.copytree(root.parent/'round66/mesh',d/'round66/mesh')
 for k in ['self','transfer','loss']:
  path=d/root.name/k
  shutil.copytree(root/k,path,ignore=shutil.ignore_patterns('*.json'))
  for cmd,out in [('run','results')]+([('displacement','displacement')] if k=='self' else []):
   subprocess.run([sys.executable,cmd+'.py'],cwd=path,check=True,stdout=subprocess.DEVNULL)
   assert (path/(out+'.json')).read_bytes()==(root/k/(out+'.json')).read_bytes()
   print(k,out,'identical')

with tempfile.TemporaryDirectory() as tmp:
 folder=root/'autonomous'
 q=Path(tmp)/root.name/folder.name
 shutil.copytree(folder,q)
 for src in ['round64/adaptive']:shutil.copytree(root.parent/src,Path(tmp)/src)
 for script,out in [('run', 'results.json'), ('trigger_check', 'trigger_check.json'), ('summary', 'summary.json')]:
  (q/out).unlink()
  subprocess.run([sys.executable,script+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
  assert (q/out).read_bytes()==(folder/out).read_bytes(),out
  print(folder.name,out,'identical')
