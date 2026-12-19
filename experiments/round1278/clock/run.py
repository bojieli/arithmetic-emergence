import subprocess,concurrent.futures
from pathlib import Path
def run(args):
 h,q,T,A,F=args
 out=Path('_'.join(map(str,args))+'.csv')
 with out.with_suffix('.tmp').open('w') as f:
  subprocess.run(['./clock',*map(str,[h,q,T,16,A,1,F])],check=True,stdout=f)
 out.with_suffix('.tmp').replace(out)
with concurrent.futures.ThreadPoolExecutor(4) as pool:
 list(pool.map(run,[(h,q,T,A,F) for h in (1,.5) for q in (4,8) for T,A,F in [(100,.02,1),(100,.01,1),(100,.005,1),(768,.08,1),(768,.08,0)]]))
