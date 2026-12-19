from pathlib import Path
import subprocess,tempfile,shutil,sys
root=Path(__file__).resolve().parent
tasks={'blindphase': 'run joint spacing', 'matter': 'run check', 'secondband': 'run nonlinear'}
with tempfile.TemporaryDirectory() as temp:
 t=Path(temp)
 for dep in []:shutil.copytree(root.parent/dep,t/dep)
 for key,cmds in tasks.items():
  q=t/root.name/key
  shutil.copytree(root/key,q,ignore=shutil.ignore_patterns('__pycache__'))
  for cmd in cmds.split():
   f=q/(('results' if cmd=='run' else 'paired' if cmd=='paired_score' else cmd)+'.json')
   check=cmd not in ('prefix','check_inverse')
   if check:f.unlink()
   subprocess.run([sys.executable,cmd+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
   if check:assert f.read_bytes()==(root/key/f.name).read_bytes(),(key,cmd)
   print(key,cmd,'verified',flush=True)
with tempfile.TemporaryDirectory() as tmp:
 q=Path(tmp)/'dimension'
 shutil.copytree(root/'dimension',q)
 (q/'results.json').unlink()
 subprocess.run([sys.executable,'run.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
 assert (q/'results.json').read_bytes()==(root/'dimension/results.json').read_bytes()
 print('dimension','run','verified')
