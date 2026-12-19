import subprocess
from concurrent.futures import ThreadPoolExecutor
def go(job):
 u,k=job
 with open(f'data/v{u}_{k}','wb') as out:
  subprocess.run(['./dynamic',str(u),'1','1','.05',str(k),'70'],stdout=out,check=True)
 print(u,k,flush=True)
with ThreadPoolExecutor(3) as pool:list(pool.map(go,[(u,k) for k in [0,1,2] for u in (0,1,.125,.625)]))
