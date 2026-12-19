import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import math
def run(t):
 w,u,k,dt,ph=t
 f='checked/'+'_'.join(map(str,t))
 with open(f,'w') as out:
  subprocess.run(['./fixed',str(u),'1','1',str(dt),str(k),str(w),str(ph*math.pi/7)],stdout=out,check=True)
 print(f,flush=True)
Path('checked').mkdir(exist_ok=True)
jobs=[(w,u,k,t,0) for k,t in [(1,.05),(0,.05),(1,.025)] for w in [70,60,80] for u in [0,1]]
jobs+=[(70,u,1,.05,1) for u in [0,1]]
with ThreadPoolExecutor(3) as pool:list(pool.map(run,jobs))
