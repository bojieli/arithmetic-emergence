from pathlib import Path
import tempfile,subprocess,sys,shutil
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
 tmp=Path(tmp)
 for sub in ['round61/twopass','round62/reset','round63/projection']:
  if (root.parent/sub).parent.name<root.name:
   shutil.copytree(root.parent/sub,tmp/sub)
 for folder in ['gain', 'core', 'edge','adaptive']:
  path=tmp/root.name/folder
  shutil.copytree(root/folder,path)
  for src,out in [('run','results.json')]+{'adaptive':[('summary','counts.md'),('reversibility','reversibility.json')],'core':[('figure','interval.svg')],'reset':[('summary','counts.md')],'projection':[('summary','counts.md'),('algebra','algebra.json'),('compare','comparison.json'),('decomposition','decomposition.json')]}.get(folder,[]):
   (path/out).unlink()
   subprocess.run([sys.executable,src+'.py'],cwd=path,check=True,stdout=subprocess.DEVNULL)
   assert (path/out).read_bytes()==(root/folder/out).read_bytes(),(folder,out)
   print(folder,out,'identical')

with tempfile.TemporaryDirectory() as tmp:
 folder=root/'tangent'
 q=Path(tmp)/root.name/folder.name
 shutil.copytree(folder,q)
 for src in []:shutil.copytree(root.parent/src,Path(tmp)/src)
 for script,out in [('run', 'results.json'), ('summary', 'summary.json')]:
  (q/out).unlink()
  subprocess.run([sys.executable,script+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
  assert (q/out).read_bytes()==(folder/out).read_bytes(),out
  print(folder.name,out,'identical')
