from pathlib import Path
import subprocess,sys,tempfile,shutil
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp)
 for dep in ['round75/transfer']:shutil.copytree(root.parent/dep,t/dep)
 for k in ['secular', 'tunedlocal']:
  q=t/root.name/k
  shutil.copytree(root/k,q,ignore=shutil.ignore_patterns('__pycache__',*(['*.bin'] if k in ['probe','secular'] else [])))
  tasks=['run']+{'tunedlocal':['templates','bank'],'scaling':['homogeneous']}.get(k,[])
  for cmd in tasks:
   out=('results' if cmd=='run' else cmd)+'.json'
   (q/out).unlink()
   subprocess.run([sys.executable,cmd+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
   assert (q/out).read_bytes()==(root/k/out).read_bytes(),(k,out)
   print(k,cmd,'verified')
with tempfile.TemporaryDirectory() as tmp:
 q=Path(tmp)/'tunedclock'
 shutil.copytree(root/q.name,q)
 for cmd,out in zip('run extra diffraction hold check verify'.split(),'results extra diffraction prospective check verification'.split()):
  f=q/(out+'.json')
  f.unlink()
  subprocess.run([sys.executable,cmd+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
  assert f.read_bytes()==(root/q.name/f.name).read_bytes()
  print(q.name,cmd,'verified')
