from pathlib import Path
import subprocess,sys,tempfile,shutil
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as temp:
 for k in ('stripe','rotate','speed'):
  d=Path(temp)/k
  shutil.copytree(root/k,d,ignore=shutil.ignore_patterns('results.json'))
  subprocess.run([sys.executable,'run.py'],cwd=d,check=True,stdout=subprocess.DEVNULL)
  assert (d/'results.json').read_bytes()==(root/k/'results.json').read_bytes()
  print(k,'identical')
with tempfile.TemporaryDirectory() as tmp:
 q=Path(tmp)/'modesum'
 shutil.copytree(root/'modesum',q,ignore=shutil.ignore_patterns('results.json'))
 for exe in ['run','verify']:
  subprocess.run([sys.executable,exe+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
 assert (q/'results.json').read_bytes()==(root/'modesum/results.json').read_bytes()
 print('modesum identical')
