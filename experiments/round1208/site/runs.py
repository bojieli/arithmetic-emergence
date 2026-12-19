import numpy as np,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
def tasks():
 for j in [3,4,5]:
  for a,W in ([(1,12),(.015625,12),(4,12),(1,8),(1,18),(1,24)] if j<5 else [(1,12)]):
   for K in (1,2):
    yield (j,a,K,W,0,12)
    if j==3 and a==1 and W==12:yield (j,a,K,W,1,12)
    if j==3 and a in (1,4) and W==12:yield (j,a,K,W,0,24)
def cases(j,a,K,W,l,d):
 if l:return [(1,8,1)]
 if d==24:return [(1,8,1)]
 return [(0,8,1),(1,8,1)]+([(1,8,0),(1,16,1)] if (j,a,W)==(3,1,12) else [])
def path(*args):return Path('data/'+'_'.join(map(str,args))+'.npz')
def run(key):
 j,a,K,W,l,d=key
 specs=cases(*key)
 if all(path(*key,*opts).exists() for opts in specs):return
 h=2.**-j
 y=np.frombuffer(subprocess.check_output(['./jet',*map(str,[K,h,a,W,1/d,l])]),dtype=float).reshape(-1,5,2,2)
 assert np.isfinite(y).all()
 for c,r,b in specs:
  z=y[:,:,c,:]
  q=np.frombuffer(subprocess.check_output(['./site',*map(str,[h,a,1,b,r,K,c,W])],input=z.tobytes()),dtype=float).reshape(481,12)
  assert np.isfinite(q).all()
  np.savez_compressed(path(*key,c,r,b),q=q)
 print(key,y.min(),y.max(),flush=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(4) as pool:list(pool.map(run,tasks()))
