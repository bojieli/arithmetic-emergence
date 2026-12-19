import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
def go(job):
 u,d=job
 f=f'data/u{u}d{d}'
 with open(f+'.bin','wb') as z,open(f+'.energy','wb') as e:
  subprocess.run(['./mix','1','0','70',str(.009208151015845567/d),'1','.05','0','600',str(u)],stdout=z,stderr=e,check=True)
 print(u,d,flush=True)
Path('data').mkdir(exist_ok=True)
with ThreadPoolExecutor(3) as pool:list(pool.map(go,[(u,d) for d in [8,4,2,1] for u in [0,.125,.625,1]]))
