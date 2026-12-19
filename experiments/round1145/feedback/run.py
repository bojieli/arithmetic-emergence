from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
Path('data').mkdir(exist_ok=True)
def run(job):
 n='data/'+'_'.join(map(str,job))
 with open(n,'wb') as out:subprocess.run(['./wave',*map(str,job)],stdout=out,check=True)
 print(n,flush=True)
jobs=[(u,d,1,.05,0) for d in (1,2,4,8) for u in (0,.125,.625,1)]
jobs+=[(u,1,h,t,k) for h,t,k in [(1,.05,1),(1,.05,2),(1,.025,0),(.5,.05,0)] for u in (0,1)]
with ThreadPoolExecutor(3) as pool:list(pool.map(run,jobs))
