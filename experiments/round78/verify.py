from pathlib import Path
import subprocess,sys,tempfile,shutil
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp)
 for dep in []:shutil.copytree(root.parent/dep,t/dep)
 (t/'round77/secular').mkdir(parents=True)
 shutil.copy(root.parent/'round77/secular/results.json',t/'round77/secular')
 for k in ['scaling']:
  q=t/root.name/k
  shutil.copytree(root/k,q,ignore=shutil.ignore_patterns('__pycache__',*(['*.bin'] if k in ['probe','secular'] else [])))
  tasks=['run']+{'tunedlocal':['templates','bank'],'scaling':['homogeneous']}.get(k,[])
  for cmd in tasks:
   out=('results' if cmd=='run' else cmd)+'.json'
   (q/out).unlink()
   subprocess.run([sys.executable,cmd+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
   assert (q/out).read_bytes()==(root/k/out).read_bytes(),(k,out)
   print(k,cmd,'verified')
