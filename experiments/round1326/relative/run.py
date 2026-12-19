from pathlib import Path
import concurrent.futures,subprocess,time
def run(case):
 p=Path(f'd{case}.bin')
 if p.exists():return
 print('start',case,time.time(),flush=True)
 with p.with_suffix('.part').open('xb') as f,p.with_suffix('.log').open('w') as log:
  subprocess.run(['./relative','4800','.125','3','1','4',str(case/100)],stdout=f,stderr=log,check=True)
 assert p.with_suffix('.part').stat().st_size==9601*383*8
 p.with_suffix('.part').replace(p)
 print('done',case,time.time(),flush=True)
with concurrent.futures.ThreadPoolExecutor(2) as pool:list(pool.map(run,[-1,1,-3,3]))
