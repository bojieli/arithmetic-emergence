import numpy as np,subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
def cases():
 for L in [1,2,4,8,16]:
  for fine,d in [(0,1),(1,1)]+([(0,2)] if L==16 else []):
   for delta,form in [(0,0),(.2,0),(-.2,0),(.2,2),(-.2,2)]:
    if d==2 and not (delta==0 or (delta==.2 and form==0)):continue
    yield L,fine,d,delta,form
def name(L,fine,d,delta,form):return Path(f'data/{L}_{fine}_{d}_{delta}_{form}.npz')
def run(key):
 L,fine,d,delta,form=key;fn=name(*key)
 if fn.exists():return
 h=.25/(2**(np.ceil(np.log2(L)/2)+fine))
 z=np.loadtxt(subprocess.check_output(['./slow',*map(str,[h,delta,form,L,d])]).splitlines())
 assert len(z)==(304 if delta==0 else 256)*4*L+1 and np.isfinite(z).all()
 np.savez_compressed(fn,z=z,h=h);print(key,flush=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(3) as pool:list(pool.map(run,cases()))
