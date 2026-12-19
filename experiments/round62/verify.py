from pathlib import Path
import tempfile,subprocess,sys,shutil
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
 tmp=Path(tmp)
 for sub in ['round61/twopass','round62/reset']:
  if (root.parent/sub).parent.name<root.name:
   shutil.copytree(root.parent/sub,tmp/sub)
 for folder in ['quadrature', 'reset']:
  path=tmp/root.name/folder
  shutil.copytree(root/folder,path)
  for src,out in [('run','results.json')]+{'reset':[('summary','counts.md')],'projection':[('summary','counts.md'),('algebra','algebra.json'),('compare','comparison.json'),('decomposition','decomposition.json')]}.get(folder,[]):
   (path/out).unlink()
   subprocess.run([sys.executable,src+'.py'],cwd=path,check=True,stdout=subprocess.DEVNULL)
   assert (path/out).read_bytes()==(root/folder/out).read_bytes(),(folder,out)
   print(folder,out,'identical')
