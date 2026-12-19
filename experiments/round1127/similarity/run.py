import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
def run(j):
 h,dt,s,a=j
 n=f'data/m_{h}_{dt}_{a}_{s}'
 with open(n+'.bin','wb') as out,open(n+'.energy','wb') as err:
  subprocess.run(['./rescale','1','0','70','.009208151015845567',str(h),str(dt),str(a),str(s or 600)],stdout=out,stderr=err,check=True)
 print(n,flush=True)
Path('data').mkdir(exist_ok=True)
with ThreadPoolExecutor(3) as pool:list(pool.map(run,[(h,dt,s,a) for h,dt in [(1,.1),(1,.05),(.5,.05)] for s in [0,200,600] for a in ([0] if s==0 else [.001,-.001])]))
