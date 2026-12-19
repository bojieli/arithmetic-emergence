from pathlib import Path
import subprocess,tempfile,shutil,sys
root=Path(__file__).resolve().parent
tasks={'cubic': 'run', 'detuned': 'run', 'longdetune': 'run prefix', 'projection': 'run compare', 'ramp': 'run images check_inverse'}
with tempfile.TemporaryDirectory() as temp:
 t=Path(temp)
 for dep in ['round79/compensation']:shutil.copytree(root.parent/dep,t/dep)
 for key,cmds in tasks.items():
  q=t/root.name/key
  shutil.copytree(root/key,q,ignore=shutil.ignore_patterns('__pycache__'))
  for cmd in cmds.split():
   f=q/(('results' if cmd=='run' else cmd)+'.json')
   check=cmd not in ('prefix','check_inverse')
   if check:f.unlink()
   subprocess.run([sys.executable,cmd+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
   if check:assert f.read_bytes()==(root/key/f.name).read_bytes(),(key,cmd)
   print(key,cmd,'verified',flush=True)
