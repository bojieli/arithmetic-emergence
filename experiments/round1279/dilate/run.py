import subprocess,concurrent.futures
from pathlib import Path
def run(args):
 s,h,q,F=args
 out=Path('_'.join(map(str,args))+'.csv')
 with out.with_suffix('.tmp').open('w') as f:
  subprocess.run(['./dilate',*map(str,[h,q,int(768*s*s),16*s,.08/s**2,1,F])],check=True,stdout=f)
 out.with_suffix('.tmp').replace(out)
 print(out,flush=True)
with concurrent.futures.ThreadPoolExecutor(4) as pool:
 list(pool.map(run,[(s,h,q,F) for s in [2,1.5,1.25] for h,q,F in [(.5,4,1),(1,8,1),(1,4,1),(1,4,0)]]))
