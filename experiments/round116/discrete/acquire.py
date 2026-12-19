from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import tempfile,subprocess
def cases():
 for L in (12,24,36,60):
  for q in (1,-1,0):
   yield L,q,10,.001
 for e,g in [(10,0),(10,-.001),(.25,.001),(2.5,.001),(20,.001),(40,.001),(60,.001),(-10,.001)]:
  yield 24,1,e,g
 for g in (.005,-.005,.01,-.01,.02,-.02):yield 24,1,10,g
 for L in [48,72]:
  for q in [-2,2]:yield L,q,10,.001
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/field'
  subprocess.run(['c++','-O3','-ffp-contract=off','-std=c++17','solve.cpp','-o',exe],check=True)
  def task(item):
   i,c=item
   raw=subprocess.check_output([exe,*map(str,c)])
   assert len(raw)==36*4*c[0]*8
   Path(str(i)+'.bin').write_bytes(raw)
   print(i,c,flush=True)
  with ThreadPoolExecutor(4) as pool:list(pool.map(task,enumerate(cases())))
