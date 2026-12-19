from pathlib import Path
import subprocess as sp,tempfile,sys,json,gzip,math
from concurrent.futures import ThreadPoolExecutor
J=[(2,2,3,2,m,.032,1) for m in [1,2,4,8]]
def trial(item):
 i,j=item
 a,b,u,v,m,g,h=j
 args=(8,1,a,b,1,1,g,120,.15,1,19.5,1e-11,276239,.467,-1.263,m,8.8,0,1560,u,v,h)
 rows=[list(map(float,t.split()))for t in sp.check_output([exe,*map(str,args)],text=True).splitlines()]
 assert len(rows)==131 and all(len(x)==27 for x in rows)
 return j,rows
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as tmp,gzip.GzipFile('extra.gz','wb',mtime=0)as f:
  exe=tmp+'/send'
  sp.run(['c++','-O3','-std=c++17','send.cpp','-o',exe],check=True)
  with ThreadPoolExecutor(3)as pool:
   for i,res in enumerate(pool.map(trial,enumerate(J))):
    f.write((json.dumps(res)+'\n').encode());print(i,flush=True)
