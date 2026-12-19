from pathlib import Path
import subprocess as sp,tempfile,sys,json,gzip,math
from concurrent.futures import ThreadPoolExecutor
import random
rng=random.Random(172905)
J=[]
for a,b,v,m,g in [(a,b,v,11,.032)for b in range(5)for v in range(5)for a in range(5)if b!=(a+2*v+1)%5]+[(a,(a+1)%5,(2*a+3)%5,m,g)for a in range(5)for m,g in [(10,.032),(3,.032),(9,.032),(11,0.)]]:
 J.append((a,b,a,v,m,g,1,len(J)*1867+901001,*[rng.uniform(-math.pi,math.pi) for _ in range(3)]))
def trial(item):
 i,j=item
 a,b,u,v,m,g,h,seed,alpha,beta,later=j
 args=(8,1,a,b,1,1,g,120,.15,1,19.5,1e-11,seed,alpha,beta,m,8.8,later-beta,1560,u,v,h)
 rows=[list(map(float,t.split()))for t in sp.check_output([exe,*map(str,args)],text=True).splitlines()]
 assert len(rows)==131 and all(len(x)==27 for x in rows)
 return j,rows
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as tmp,gzip.GzipFile('data.gz','wb',mtime=0)as f:
  exe=tmp+'/send'
  sp.run(['c++','-O3','-std=c++17','send.cpp','-o',exe],check=True)
  with ThreadPoolExecutor(3)as pool:
   for i,res in enumerate(pool.map(trial,enumerate(J))):
    f.write((json.dumps(res)+'\n').encode());print(i,flush=True)
