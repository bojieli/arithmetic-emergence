from pathlib import Path
import concurrent.futures,subprocess,time
def run(case):
 p=Path(f'case{case}.bin')
 if p.exists():return
 print('start',case,time.time(),flush=True)
 with p.with_suffix('.part').open('xb') as f:
  subprocess.run(['./flux','4800','.125',str(case),'0','0','1'],stdout=f,check=True)
 assert p.with_suffix('.part').stat().st_size==9601*383*8
 p.with_suffix('.part').replace(p)
 print('done',case,time.time(),flush=True)
with concurrent.futures.ThreadPoolExecutor(2) as pool:list(pool.map(run,[0,3,5,6]))
