from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, subprocess
def path(j,a,m,b,r,K,c,W):return Path(f'data/{j}_{a}_{m}_{b}_{r}_{K}_{c}_{W}.npz')
def run(key):
 dest=path(*key)
 if dest.exists():return
 j,*d=key
 q=np.frombuffer(subprocess.check_output(['./local',str(2.**(-j)),*map(str,d)]),dtype=float).reshape(481,12)
 assert np.isfinite(q).all() and q[-1,0]==60
 np.savez_compressed(dest,q=q)
 print(*key,flush=True)
def tasks():
 for j,b,r in [(3,1,8),(4,1,8),(3,0,8),(3,1,16),(5,1,8)]:
  for a,W in ([(1,12),(.015625,12),(4,12),(1,8),(1,18),(1,24)] if b==1 and r==8 and j<=4 else [(1,12)]):
   for K in (1,2):
    for m in [0,1]:
     for c in range(2+m):
      yield (j,a,m,b,r,K,c,W)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(4) as pool:list(pool.map(run,tasks()))
