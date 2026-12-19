import subprocess as sp,tempfile,gzip,random,json,math
from read import read
from concurrent.futures import ThreadPoolExecutor
cases=[(a,b)for a in range(5)for b in range(5)]
import cmath
def calibrate():
 with gzip.open('../../round180/basis/data.gz')as f:
  launch=json.loads(next(f))
 assert launch[:2]==[0,0]
 def gain(r,ch):
  z,A,B=[complex(*r[j:j+2])for j in [18+2*ch,22,24]]
  return (z*A/B).real*abs(B/A)
 return [[gain(rows[39],ch)for v,rows in launch[-1][:5]]for ch in (0,1)]
gains=calibrate()
def driver(r):
 V,A,B=[complex(*r[i:i+2]) for i in [2,4,6]]
 t=-4*cmath.phase(V*A*B.conjugate())
 return [[h*y for y in joint(u)]for u in [t+.2,t-.2]for h in (-1,.5,-.5)]+[None]
def det(M):
 if not M:return 1.
 return sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]])for j in range(len(M)))
def joint(u):
 X=[[g[j]*math.sin(k*(j*math.tau/5-u)) for j in range(5)]for k in [1,2]for g in gains]
 w=[(-1)**j*det([r[:j]+r[j+1:] for r in X]) for j in range(5)]
 w=[s/math.hypot(*w)for s in w]
 assert max(abs(sum(x*y for x,y in zip(w,row)))/math.hypot(*row) for row in X)<1e-9
 return w
def acquire(exe,tmp,i,a,b,mask=3,g=.032):
 seed=9100042+233*i
 rng=random.Random(seed);x,y,z=[rng.uniform(-math.pi,math.pi) for j in range(3)]
 path=tmp+'/state'
 decisions=[]
 def sim(mode,answer=None):
  args=(8,1,a,b,1,1,g,120,.15,1,26.2,1e-11,seed,x,y,mask,8.8,0,1600 if mode else 1380,a,-1,1,0,34,mode,path,int(answer is not None),z,*(answer or [0]*5))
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
