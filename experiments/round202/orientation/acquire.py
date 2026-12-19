import itertools,random,subprocess as sp,tempfile,gzip,json
from concurrent.futures import ThreadPoolExecutor
def cases():
 rng=random.Random(202445)
 for m in [15,14,13,11,7,0]:
  for a,b,c,v in itertools.product(range(5),repeat=4):
   if m in [14,13,11,7]and [a,b,c,v][[14,13,11,7].index(m)]:continue
   if m==0 and (a or c):continue
   for q in ([0,1,2]if m==15 else [1+(a+b+c+v)%2]):
    x,y,z=[rng.uniform(-3.141592653589793,3.141592653589793)for i in range(3)]
    delay=rng.randrange(5)
    job=[2,q,a,b,c,v,m or 15,36,128,.032 if m else 0,x,y,z,z+.181,.1,rng.uniform(-.14,.14),*[rng.uniform(.75,1.25)for _ in range(4)]]
    yield delay,job
    if q and m==15:yield delay,[2,-q,(-a)%5,b,(-c)%5,*job[5:]]
def sim(group):
 data=''.join(' '.join(map(str,j))+'\n'for delay,j in group)
 out=sp.check_output([exe],text=True,input=data).splitlines()
 values=[]
 for (delay,j),r in zip(group,out,strict=True):
  raw=list(map(float,r.split()))
  assert len(raw)==326
  values.append((raw[5*delay:5*delay+305],[delay,j,raw[-1]]))
 return values
if __name__=='__main__':
 jobs=list(cases());random.Random(20260).shuffle(jobs)
 with tempfile.TemporaryDirectory()as d,gzip.GzipFile('inputs.gz','wb',mtime=0,compresslevel=3)as f,gzip.GzipFile('key.gz','wb',mtime=0)as key:
  exe=d+'/sim';sp.run(['c++','-std=c++17','-O3','apart.cpp','-o',exe],check=True)
  with ThreadPoolExecutor(3)as pool:
   for i,rows in enumerate(pool.map(sim,[jobs[j:j+10]for j in range(0,len(jobs),10)])):
    for x,k in rows:
     f.write((json.dumps(x)+'\n').encode());key.write((json.dumps(k)+'\n').encode())
    if i%10==0:print(i,flush=True)
