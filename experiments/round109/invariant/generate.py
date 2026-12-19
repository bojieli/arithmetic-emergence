from concurrent.futures import ThreadPoolExecutor
from subprocess import run
from tempfile import TemporaryDirectory
import pathlib,json
defs=[(l,q,48 if l==12 or (l==24 and q==1) else 2,10,.001)for l in [12,24,36,60] for q in (1,0,-1)]+[(l,q,2,10,.001)for l in (48,72)for q in (-2,2)]+[(12,1,48,-10,.001),(12,1,48,-10,-.001),(12,1,48,2.5,.001)]
with TemporaryDirectory() as d:
 exe=d+'/solver'
 run(['clang++','-std=c++17','-O3','-ffp-contract=off','history.cpp','-o',exe],check=True)
 def calc(par):
  r=run([exe,*map(str,par)],capture_output=True,text=True,check=True)
  print(par,flush=True)
  return [par,[list(map(float,row.split())) for row in r.stdout.splitlines()]]
 with ThreadPoolExecutor(4)as pool:
  pathlib.Path('records.json').write_text(json.dumps(list(pool.map(calc,defs)),allow_nan=False))
