import itertools,gzip,subprocess as sp,tempfile,random,math,json
from pathlib import Path
from times import reference
from concurrent.futures import ThreadPoolExecutor
groups=[(8,j)for j in (15,0,18,14,13,11,7)]
gain,W=json.loads(Path('launch.json').read_text());gain=gain[2]
def trial(pair):
 D,m=pair
 rng=random.Random(1895678)
 jobs=[]
 for a,b,c,d in itertools.product(range(5),repeat=4):
  x,y=[rng.uniform(-math.pi,math.pi) for k in (0,1)]
  eta=rng.uniform(-math.pi,math.pi)
  jobs.append([a,b,c,d,-1 if m<0 else 1,-1,m if 0<m<15 else 15,1600,.032 if m else 0,x,y,.181,eta,1,.2 if m==18 else .1,*W])
 data=' '.join(map(str,target+[.45*gap]))+'\n'+''.join(' '.join(map(str,v))+'\n'for v in jobs)
 out=sp.check_output([exe,str(D)],input=data,text=True).splitlines()
 assert len(out)==len(jobs)==625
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
