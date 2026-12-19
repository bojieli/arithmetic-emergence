import subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
def go(t):
 w,u,a,s=t
 with open(f'data/e{w}_{u}_{a}_{s}','wb') as out:
  subprocess.run(['./extend',str(u),'1','1','.05','0',str(w),str(a),str(s)],stdout=out,check=True)
 print(t,flush=True)
jobs=[(w,u,0,600) for w in (60,80,70) for u in (0,1)]+[(70,u,a,s) for s in (200,600) for u in (0,1) for a in [-.001,.001]]
with ThreadPoolExecutor(3) as pool:list(pool.map(go,jobs))
