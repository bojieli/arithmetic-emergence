import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
plans=[('full',2,1,.1,1600,70,40000),('mixed',2,1,.1,1600,70,40000),('ideal',0,1,.1,1600,70,40000),('reduced',0,1,.1,1600,70,40000),('ideal',0,1,.1,1600,50,40000),('ideal',1,1,.1,1600,70,40000),('ideal',0,.5,.1,1600,70,40000),('ideal',0,1,.05,1600,70,40000),('ideal',0,1,.1,3200,70,40000),('ideal',0,.5,.05,3200,70,40000),('ideal',1,.5,.05,3200,70,40000),('ideal',2,1,.1,1600,70,1000)]
def run(item):
 i,b=item
 tag,mode,h,dt,L,W,T=plans[i]
 path=Path(f'{i}_{b}.txt')
 with open(tag+'.bin','rb') as f,path.open('wb') as a:
  subprocess.run(['./bit',*map(str,[T,h,dt,L,W,b,mode])],stdin=f,stdout=a,check=True)
 print(i,b,path.stat().st_size,flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(5) as pool:list(pool.map(run,[(i,b) for i in range(len(plans)) for b in (1,-1)]))
