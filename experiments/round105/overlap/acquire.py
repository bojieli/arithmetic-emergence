from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,tempfile,sys
def cases():
 for b in range(1,5):
  for a in range(5):
   for j in range(5 if a else 1):
    yield a,b,j
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as tmp:
  exe=tmp+'/e'
  subprocess.run(['c++','-O3','-std=c++17','evolution.cpp','-o',exe],check=True)
  target=Path(sys.argv[1]) if len(sys.argv)>1 else Path('samples')
  target.mkdir(exist_ok=True)
  def job(case):
   subprocess.run([exe,'84',*map(str,case),'24',str(target/(''.join(map(str,case))))],check=True)
  with ThreadPoolExecutor(5) as pool:
   for i,_ in enumerate(pool.map(job,cases())):
    if i%10==0:print(i,flush=True)
