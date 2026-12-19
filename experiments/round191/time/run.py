import itertools,gzip,subprocess as sp,tempfile,random,math,json
from pathlib import Path
from times import reference
from concurrent.futures import ThreadPoolExecutor
groups=[(8,j)for j in range(11)]
gain,W=json.loads(Path('launch.json').read_text());gain=gain[2]
def trial(pair):
 D,m=pair
 rng=random.Random(1911125)
 jobs=[]
 for a,b,c,d in itertools.product(range(5),repeat=4):
  x,y=[rng.uniform(-math.pi,math.pi) for k in (0,1)]
  eta=rng.uniform(-math.pi,math.pi)
  e=[rng.uniform(-1,1)for _ in range(4)]
  h=[.001,.003,.01,.03,.01,0,0,0,0,0,0][m]
  if m in [5,6] and (c,d)!=((2*a+b)%5,(a+3*b)%5):continue
  w=[v*(1+h*e[j//2 if m!=4 else 0])for j,v in enumerate(W)]
  jobs.append([a,b,c,d,-1 if m<0 else 1,-1,[14,13,11,7][m-7]if m>=7 else 15,32000 if m in [5,6] else 1600,.032 if m!=6 else 0,x,y,.181,eta,1,.1,*w])
 data=' '.join(map(str,target+[.45*gap]))+'\n'+''.join(' '.join(map(str,v))+'\n'for v in jobs)
 out=sp.check_output([exe,str(D)],input=data,text=True).splitlines()
 assert len(out)==len(jobs)==(25 if m in [5,6]else 625)
 return [D,m,jobs,[list(map(float,row.split()))for row in out]]
if __name__=='__main__':
 target,gap,_=reference()
 with tempfile.TemporaryDirectory()as d,gzip.GzipFile('data.gz','wb',mtime=0,compresslevel=3)as f:
  exe=d+'/sim'
  sp.run(['c++','-O3','-std=c++17','sim.cpp','-o',exe],check=True)
  with ThreadPoolExecutor(3)as pool:
   for r in pool.map(trial,groups):
    f.write((json.dumps(r)+'\n').encode())
    print(r[:2],flush=True)
