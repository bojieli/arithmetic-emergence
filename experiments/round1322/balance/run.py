from pathlib import Path
import concurrent.futures,subprocess,time
def run(case):
 s,i=case; p=Path(f'run{s}_{i}.bin')
 if p.exists():return
 print('start',case,time.time(),flush=True)
 with p.with_suffix('.part').open('xb') as f:
  subprocess.run(['./balance','4800','.125','3',str(s),str(i),'1'],stdout=f,check=True)
 assert p.with_suffix('.part').stat().st_size==9601*383*8
 p.with_suffix('.part').replace(p)
 print('done',case,time.time(),flush=True)
with concurrent.futures.ThreadPoolExecutor(2) as pool:list(pool.map(run,[(1.125,3),(1.125,2),(1,3),(1,2),(1.125,4)]))
