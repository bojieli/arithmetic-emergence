from pathlib import Path
import subprocess,tempfile,sys,shutil
root=Path(__file__).resolve().parent

with tempfile.TemporaryDirectory() as tmp:
 folder=root/'normal'
 q=Path(tmp)/root.name/folder.name
 shutil.copytree(folder,q)
 for src in ['round69/extension']:shutil.copytree(root.parent/src,Path(tmp)/src)
 for script,out in [('run', 'results.json')]:
  (q/out).unlink()
  subprocess.run([sys.executable,script+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
  assert (q/out).read_bytes()==(folder/out).read_bytes(),out
  print(folder.name,out,'identical')

with tempfile.TemporaryDirectory() as tmp:
 folder=root/'review'
 q=Path(tmp)/root.name/folder.name
 shutil.copytree(folder,q)
 for src in []:shutil.copytree(root.parent/src,Path(tmp)/src)
 for script,out in [('run', 'results.json')]:
  (q/out).unlink()
  subprocess.run([sys.executable,script+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
  assert (q/out).read_bytes()==(folder/out).read_bytes(),out
  print(folder.name,out,'identical')

with tempfile.TemporaryDirectory() as tmp:
 folder=root/'tradeoff'
 q=Path(tmp)/root.name/folder.name
 shutil.copytree(folder,q)
 for src in []:shutil.copytree(root.parent/src,Path(tmp)/src)
 for script,out in [('run', 'results.json')]:
  (q/out).unlink()
  subprocess.run([sys.executable,script+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
  assert (q/out).read_bytes()==(folder/out).read_bytes(),out
  print(folder.name,out,'identical')

with tempfile.TemporaryDirectory() as tmp:
 folder=root/'localized'
 q=Path(tmp)/root.name/folder.name
 shutil.copytree(folder,q)
 for src in ['round63/finite']:shutil.copytree(root.parent/src,Path(tmp)/src)
 for script,out in [('run', 'results.json')]:
  (q/out).unlink()
  subprocess.run([sys.executable,script+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
  assert (q/out).read_bytes()==(folder/out).read_bytes(),out
  print(folder.name,out,'identical')
for key,checks in [('phase',['run']),('correction',['run','verify','inverse','recover','windows'])]:
 with tempfile.TemporaryDirectory() as tmp:
  path=Path(tmp)/key
  shutil.copytree(root/key,path)
  for task in checks:
   out={'run':'results','recover':'recovered'}.get(task,task)+'.json'
   if task!='verify':(path/out).unlink()
   subprocess.run([sys.executable,task+'.py'],cwd=path,check=True,stdout=subprocess.DEVNULL)
   if task!='verify':assert (path/out).read_bytes()==(root/key/out).read_bytes(),out
   print(key,task,'verified')
