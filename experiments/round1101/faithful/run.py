import subprocess
from concurrent.futures import ThreadPoolExecutor
from itertools import product
plan=[(i,j,2 if i else 3) for i,j in product([0,1,-1],[1,-1])]+[(1,1,1),(1,-1,1)]
def run(v):
 i,j,mode=v
 filename=f'{i}_{j}_{mode}.txt'
 with open(f'{i}_{j}.bin','rb') as inp,open(filename,'wb') as out:
  subprocess.run(['./multi','40000','1','.1','1600','70','1',str(mode)],stdin=inp,stdout=out,check=True)
 print(filename,flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(4) as pool:list(pool.map(run,plan))
