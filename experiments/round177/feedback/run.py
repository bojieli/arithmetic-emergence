import subprocess as sp,tempfile,gzip,random,json,math
from read import read
cases=[(2,1),(1,0),(3,4),(4,2),(0,3)]
def driver(label,offset):return (label+offset)%5 if label!=5 else -1
def acquire(exe,tmp,i,a,b,mask=3,g=.032):
 seed=994712+233*i
 rng=random.Random(seed);x,y,z=[rng.uniform(-math.pi,math.pi) for j in range(3)]
 path=tmp+'/state'
 def sim(mode,answer=-1):
  args=(8,1,a,b,1,1,g,120,.15,1,26.2,1e-11,seed,x,y,mask,8.8,0,1600 if mode else 1380,a,-1,1,0,34,mode,path,answer,z)
  rows=[list(map(float,l.split()))for l in sp.check_output([exe,*map(str,args)],text=True).splitlines()]
  assert all(len(r)==27 for r in rows)
  return rows
 start=sim(0)
 assert len(start)==86 and abs(start[34][0]-29.4)<1e-8
 label=read(start[34],0,1)[0]
 branches=[(ans,sim(1,ans)) for ans in (driver(label,0),driver(label,1),-1)]
 if i==0:
  direct=sim(-1)
  assert direct[:86]==start
  assert all(x[:1]+x[2:]==y[:1]+y[2:] for x,y in zip(direct[85:],branches[-1][1],strict=True))
 assert len(branches[0][1])==56
 return [a,b,seed,mask,g,start,branches]
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as d,gzip.GzipFile('data.gz','wb',mtime=0)as f:
  exe=d+'/send'
  sp.run(['c++','-O3','-std=c++17','send.cpp','-o',exe],check=True)
  for i,(a,b) in enumerate(cases):
   f.write((json.dumps(acquire(exe,d,i,a,b))+'\n').encode());print(i,flush=True)
