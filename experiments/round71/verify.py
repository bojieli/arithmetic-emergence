from pathlib import Path
import subprocess,sys,tempfile,shutil
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp)
 for dep in ['round66/joint', 'round69/extension', 'round70/normal', 'round70/phase', 'round70/localized']:shutil.copytree(root.parent/dep,t/dep)
 for k in ['alternating', 'full', 'parity', 'odd', 'moving']:
  q=t/root.name/k
  shutil.copytree(root/k,q,ignore=shutil.ignore_patterns('__pycache__'))
  tasks=['run']+{'odd':['signs','reflection'],'moving':['audit'],'elliptic':['verify','local']}.get(k,[])
  for cmd in tasks:
   out=('results' if cmd=='run' else cmd)+'.json'
   if cmd!='verify':(q/out).unlink()
   subprocess.run([sys.executable,cmd+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
   if cmd!='verify':assert (q/out).read_bytes()==(root/k/out).read_bytes(),(k,out)
   print(k,cmd,'verified')
