from pathlib import Path
import itertools,subprocess as sp,tempfile,json,gzip,math,random
from concurrent.futures import ThreadPoolExecutor
rng=random.Random(176098)
blocks=[]
for q in range(1,5):
 for pair in itertools.combinations(range(1,5),2):
  states=[]
  for a in pair:states.append([a,q*pow(a,-1,5)%5,*[rng.uniform(-math.pi,math.pi) for _ in range(3)],rng.randrange(1000000000)])
  blocks.append([q,states])
def trial(j):
 i,d,m=j
 q,states=blocks[i];a,v,x,b,y,seed=states[d];u,w,z,_,l,_=states[1-d]
 if m==-2:a,x=u,z
 if m==-4:v,y=w,l
 path=tmp+(f'/{1-d}.bin' if m>0 else f'/{d}.bin' if m==-1 else f'/hybrid{d}_{m}.bin')
 job=(8,1,a,2,1,1,.032,120,.15,1,19.5,1e-11,seed,x,b,11,8.8,y-b,1560,a,v,1,max(-1,m),path)
 res=sp.run([exe,*map(str,job)],text=True,capture_output=True,check=True)
 rows=[list(map(float,r.split()))for r in res.stdout.splitlines()]
 assert len(rows)==132 and rows[34][0]==rows[35][0]
 return j,[rows[n]for n in (34,35,115,126)],list(map(float,res.stderr.split()))
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as tmp,gzip.GzipFile('data.gz','wb',mtime=0)as f:
  exe=tmp+'/send'
  sp.run(['c++','-O3','-std=c++17','send.cpp','-o',exe],check=True)
  with ThreadPoolExecutor(2)as pool:
   for i in range(len(blocks)):
    for m in [-1,2,4,-2,-4]:
     for row in pool.map(trial,[(i,d,m)for d in range(2)]):
      f.write((json.dumps(row)+'\n').encode());print(row[0],flush=True)
