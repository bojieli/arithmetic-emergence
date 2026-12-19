from pathlib import Path
import subprocess
from concurrent.futures import ThreadPoolExecutor
jobs=[(h,0,64,0) for h in [.25,.125]]+[(h,kind,delay,sign) for h in [.25,.125] for kind in [1,2] for delay in [32,64,0] for sign in [1,-1]]
def name(h,kind,delay,sign):return Path(f'data/{h}_{kind}_{delay}_{sign}.dat')
def run(job):
 h,kind,delay,sign=job
 d=subprocess.check_output(['./delay',*map(str,[1,12,max(kind,1),h,4,sign,128,96,1,1,delay])])
 assert len(d.splitlines())==(216+delay)*4+1
 name(*job).write_bytes(d)
 print(job,flush=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(2) as pool:list(pool.map(run,jobs))
