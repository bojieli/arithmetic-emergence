import subprocess as sp,tempfile,gzip,random,json,math
from read import read
from concurrent.futures import ThreadPoolExecutor
cases=[(a,b)for a in range(5)for b in range(5)]
import cmath
def driver(r):
 V,A,B=[complex(*r[i:i+2]) for i in [2,4,6]]
 t=-4*cmath.phase(V*A*B.conjugate())
 return [j*math.tau/5 for j in range(5)]+[1.37,-1.94,100]
def acquire(exe,tmp,i,a,b,mask=3,g=.032):
 seed=3100042+233*i
 rng=random.Random(seed);x,y,z=[rng.uniform(-math.pi,math.pi) for j in range(3)]
 path=tmp+'/state'
 decisions=[]
 def sim(mode,answer=100):
  args=(8,1,a,b,1,1,g,120,.15,1,26.2,1e-11,seed,x,y,mask,8.8,0,1600 if mode else 1380,a,-1,1,0,34,mode,path,answer,z)
  cmd=[exe,*map(str,args)]
  if mode==0:
   with sp.Popen(cmd,text=True,stdin=sp.PIPE,stdout=sp.PIPE)as proc:
    prefix=[proc.stdout.readline()for _ in range(44)]
    assert proc.stdout.readline().strip()=='READY'
    row=list(map(float,prefix[34].split()))
    assert abs(row[0]-29.4)<1e-8
    decisions.extend(driver(row[9:18]))
    rest,_=proc.communicate('1\n')
    assert proc.returncode==0
    lines=prefix+rest.splitlines()
  else:lines=sp.check_output(cmd,text=True).splitlines()
  rows=[list(map(float,l.split()))for l in lines]
  assert all(len(r)==27 for r in rows)
  return rows
 start=sim(0)
 assert len(start)==86 and abs(start[34][0]-29.4)<1e-8
 branches=[(ans,sim(1,ans)) for ans in decisions]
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
  def work(i):
   with tempfile.TemporaryDirectory()as tmp:return acquire(exe,tmp,i,*cases[i])
  with ThreadPoolExecutor(3)as pool:
   for i,x in enumerate(pool.map(work,range(len(cases)))):
    f.write((json.dumps(x)+'\n').encode());print(i,flush=True)
