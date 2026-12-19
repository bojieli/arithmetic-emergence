import subprocess
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
Path('half').mkdir(exist_ok=True)
def run(pair):
 i,j=pair; tag=f'{i}_{j}'
 with open(tag+'.bin','rb') as h,open('half/'+tag+'_2.txt','wb') as w:
  subprocess.run(['./multi','40000','1','.05','1600','70','1','2'],stdin=h,stdout=w,check=True)
 print(tag,flush=True)
with ThreadPoolExecutor(4) as pool:list(pool.map(run,product([1,-1],repeat=2)))
