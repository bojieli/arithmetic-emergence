from pathlib import Path
import subprocess as sp,tempfile,sys,json,gzip,math
from concurrent.futures import ThreadPoolExecutor
J=[]
for h in [1,0]:
 for b in [2,0,1,3,4]:
  J.append((2,b,3,b,15,.032,h))
 for m in [0,3,12,7,11,13,14,5,6,9,10]:J.append((2,2,3,2,m,.032,h))
 J.append((2,2,3,2,15,0,h))
for v in [0,1,2,3,4]:
 for u in [0,1,2,3,4]:
  if (u,v)!=(3,2):J.append((2,2,u,v,15,.032,1))
def trial(item):
 i,j=item
 a,b,u,v,m,g,h=j
 args=(8,1,a,b,1,1,g,120,.15,1,19.5,1e-11,276239,.467,-1.263,m,8.8,0,1560,u,v,h)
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
