import subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
def name(h,d,a,sign,kind):return Path(f'data/{h}_{d}_{a}_{sign}_{kind}.dat')
def tasks():
 for h,d in [(.25,4),(.125,4),(.25,8)]:
  for a,sign in [(1,1),(.0625,1),(1,-1)]:
   if (d==8 or h<.25) and (a!=1 or sign!=1):continue
   for kind in range(3):yield h,d,a,sign,kind
def run(key):
 h,d,a,sign,kind=key
 f=name(*key)
 if f.exists():return
 q=subprocess.check_output(['./central',*map(str,[1,12,max(1,kind),h,d,int(kind>0),128,96,a,sign])])
 assert len(q.splitlines())==865
 f.write_bytes(q);print(key,flush=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(2) as pool:list(pool.map(run,tasks()))
