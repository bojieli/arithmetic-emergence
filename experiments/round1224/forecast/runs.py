import sys
sys.path.insert(0,'../../round1220/null')
from mapping import *
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess
ratios=[1,.8,1.25,.95]
def cases():
 for j,d in [(1,4),(2,4),(2,8),(3,4)]:
  for r in ratios:yield j,d,r
def file(j,d,r):return Path(f'data/{j}_{d}_{r}.npz')
def coeff(r):
 U=np.arange(296*128+1)/128;u=U.copy()
 for _ in range(8):
  z,rho=null(u,r);u-=(z-U)/rho**2
 z,rho=null(u,r)
 assert max(abs(z-U))<1e-9
 return 1/rho
def run(key):
 j,d,r=key
 if file(*key).exists():return
 y=np.frombuffer(subprocess.check_output(['./pert',str(2.**-j),str(d)],input=coeff(r).tobytes()),dtype=float).reshape(-1,5,5)
 assert np.isfinite(y).all() and y.shape==(2369,5,5)
 np.savez_compressed(file(*key),q=y)
 print(key,flush=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(4) as pool:list(pool.map(run,cases()))
