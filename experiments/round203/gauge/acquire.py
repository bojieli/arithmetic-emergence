import json,subprocess as sp,gzip,tempfile
from concurrent.futures import ThreadPoolExecutor
def sim(group):
 rows=sp.check_output([exe],input=''.join(' '.join(map(str,j))+'\n'for delay,j in group),text=True).splitlines()
 return [list(map(float,r.split()))[5*delay:5*delay+305]for (delay,j),r in zip(group,rows,strict=True)]
keys=list(map(json.loads,gzip.open('../../round202/orientation/key.gz')))
jobs=[(delay,[j[0],2,*j[2:]])for delay,j,peak in keys if j[1]==1 and j[6]==15 and j[9]]
assert len(jobs)==625
with tempfile.TemporaryDirectory()as d,gzip.GzipFile('inputs.gz','wb',mtime=0)as f:
 exe=d+'/sim';sp.run(['c++','-std=c++17','-O3','apart.cpp','-o',exe],check=True)
 with ThreadPoolExecutor(3)as pool:
  for i,b in enumerate(pool.map(sim,[jobs[j:j+10]for j in range(0,625,10)])):
   for row in b:f.write((json.dumps(row)+'\n').encode())
   if i%10==0:print(i,flush=True)
