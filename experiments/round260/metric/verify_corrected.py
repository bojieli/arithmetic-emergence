from pathlib import Path
import tempfile,subprocess,sys,hashlib,math,json,shutil
root=Path(__file__).resolve().parent
for row in (root/'correction.sha256').read_text().splitlines():
 h,f=row.split(maxsplit=1)
 assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h,f
def compare(x,y):
 if isinstance(x,dict):
  assert x.keys()==y.keys()
  for k in x:compare(x[k],y[k])
 elif isinstance(x,list):
  assert len(x)==len(y)
  for a,b in zip(x,y):compare(a,b)
 elif isinstance(x,float):assert math.isclose(x,y,rel_tol=1e-10,abs_tol=1e-10),(x,y)
 else:assert x==y
with tempfile.TemporaryDirectory() as td:
 wd=Path(td)
 for f in root.iterdir():
  if f.suffix in ('.bin','.json','.py') and f.name not in ('results.json','corrected_results.json'):shutil.copyfile(f,wd/f.name)
 subprocess.run([sys.executable,'-B','corrected_analysis.py'],cwd=td,check=True,stdout=subprocess.DEVNULL)
 v=json.loads((wd/'corrected_results.json').read_text())
 compare(json.loads((root/'corrected_results.json').read_text()),v)
 print('Verified corrected spatial reception, including unscaled endpoint')
 print(v['checks'],v['summary'])
