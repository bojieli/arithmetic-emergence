from pathlib import Path
import subprocess,sys,tempfile,shutil
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as temp:
 for k in ('joint','time','mesh','estimator','duration'):
  d=Path(temp)/k
  shutil.copytree(root/k,d,ignore=shutil.ignore_patterns('results.json'))
  subprocess.run([sys.executable,'run.py'],cwd=d,check=True,stdout=subprocess.DEVNULL)
  assert (d/'results.json').read_bytes()==(root/k/'results.json').read_bytes()
  print(k,'identical')
