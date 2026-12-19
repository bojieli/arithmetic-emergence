"""Standard-library scoring replay against archived forecasts and detector records."""
from pathlib import Path
import hashlib,sys,subprocess,os,shutil,tempfile,json,math
root=Path(__file__).resolve().parent
def check(record):
 for row in (root/record).read_text().splitlines():
  h,name=row.split(maxsplit=1)
  assert hashlib.sha256((root/name).read_bytes()).hexdigest()==h,name
def compare(x,y):
 if isinstance(x,dict):
  assert x.keys()==y.keys()
  for k in x:compare(x[k],y[k])
 elif isinstance(x,list):
  assert len(x)==len(y)
  for a,b in zip(x,y):compare(a,b)
 elif isinstance(x,float):assert math.isclose(x,y,rel_tol=1e-11,abs_tol=1e-14),(x,y)
 else:assert x==y
for h in ('prospective.sha256','data.sha256','result.sha256'):check(h)
with tempfile.TemporaryDirectory() as w:
 for f in root.iterdir():
  if f.is_file() and f.suffix in ('.json','.log','.bin','.py') and f.name not in ('results.json','paired.json','ratios.json'):shutil.copyfile(f,Path(w)/f.name)
 for name in ('analyze.py','paired.py','compare.py'):
  subprocess.run([sys.executable,'-B',name],cwd=w,check=True,stdout=subprocess.DEVNULL)
 for f in ('results.json','paired.json','ratios.json'):
  compare(json.loads((root/f).read_text()),json.loads((Path(w)/f).read_text()))
 d=json.loads((Path(w)/'results.json').read_text())
 rows=[x for c in d['cases'].values() for x in c['results'].values()]
 print('Free failures',sum(v['free_fraction']>=.01 for v in rows),'of',len(rows))
 print('Neutral-only failures',sum(abs(v['projection'])>=.05 for v in rows),'of',len(rows))
 for k,v in d['summary'].items():print(k,v['dv'])
 print('Verified archived inputs and paired and raw scores')
