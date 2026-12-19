from pathlib import Path
import subprocess,sys,tempfile,shutil
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp)
 for dep in []:shutil.copytree(root.parent/dep,t/dep)
 for k in ['selfsource', 'gradient', 'force']:
  q=t/root.name/k
  shutil.copytree(root/k,q,ignore=shutil.ignore_patterns('__pycache__'))
  tasks=['run']+{'odd':['signs','reflection'],'moving':['audit'],'elliptic':['verify','local']}.get(k,[])
  for cmd in tasks:
   out=('results' if cmd=='run' else cmd)+'.json'
   if cmd!='verify':(q/out).unlink()
   subprocess.run([sys.executable,cmd+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
   if cmd!='verify':assert (q/out).read_bytes()==(root/k/out).read_bytes(),(k,out)
   print(k,cmd,'verified')
with tempfile.TemporaryDirectory() as tmp:
 q=Path(tmp)/'testclock'
 shutil.copytree(root/'testclock',q)
 for k in ['run','gpu','resonance','bloch','periodic','eigen','gap','verify']:
  f=('results' if k=='run' else k)+'.json'
  if k!='verify':(q/f).unlink()
  subprocess.run([sys.executable,k+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
  if k!='verify':assert (q/f).read_bytes()==(root/'testclock'/f).read_bytes()
  print('testclock',k,'verified')
