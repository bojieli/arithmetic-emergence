from pathlib import Path
import subprocess as sp,tempfile,json,gzip
from concurrent.futures import ThreadPoolExecutor
J=[(a,a,v,-1)for v in range(1,5)for a in (1,2)]+[(a,3-a,v,h)for h in (2,5,4,7)for v in range(1,5)for a in (1,2)]+[(1,1,1,7),(2,2,1,7)]
def trial(j):
 a,k,v,h=j
 job=(8,1,a,2,1,1,.032,120,.15,1,19.5,1e-11,276239,.467,-1.263,11,8.8,0,1560,a,(v if a==1 else 3*v%5),1,h,tmp+f'/{k}-{v}.bin')
 q=sp.run([exe,*map(str,job)],text=True,capture_output=True,check=True)
 rows=[list(map(float,r.split()))for r in q.stdout.splitlines()]
 assert len(rows)==132 and rows[34][0]==rows[35][0]
 return j,rows,list(map(float,q.stderr.split()))
with tempfile.TemporaryDirectory()as tmp,gzip.GzipFile('data.gz','wb',mtime=0)as f:
 exe=tmp+'/send'
 sp.run(['c++','-O3','-std=c++17','send.cpp','-o',exe],check=True)
 with ThreadPoolExecutor(2)as pool:
  for group in (J[:8],J[8:]):
   for res in pool.map(trial,group):
    print(res[0],flush=True);f.write((json.dumps(res)+'\n').encode())
