import subprocess as sp,math,itertools,random,json,gzip,tempfile
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from build import cpp
d=math.tau/5
def launch(a,b,c,v,mask=15,t=0,u=.181,phi=0,eta=0,amp=.1,L=36,q=1,g=.032,shift=0,D=2):
 return [D,q,a,b,c,v,mask,L,D*60,g,phi,eta,t,u,amp,shift]
def sim(jobs):
 text=''.join(' '.join(map(str,x))+'\n'for x in jobs)
 out=sp.check_output([exe],text=True,input=text).splitlines()
 rows=[list(map(float,row.split()))for row in out]
 assert len(rows)==len(jobs)and all(len(r)==306 for r in rows)
 return rows
def dot(a,b):return math.fsum(u*v for u,v in zip(a,b))
def fit():
 jobs=[launch(0,0,0,0,m)for m in [1,2,4,8]]
 for m,j in itertools.product((3,12),range(3)):
  jobs.extend(launch(0,j,0,j,m,t=h*d*5/4,u=h*d*5/4)for h in range(4))
 rows=sim(jobs)
 bases=[r[:-1]for r in rows[:4]];rhs=[0j]*4
 for k in range(4,28,4):
  for j in range(2):
   bases.append([(a-b)/2 for a,b in zip(rows[k+j][:-1],rows[k+j+2][:-1])])
   rhs.append([1,1j][j])
 w=[0j]*305;orth=[];diags=[]
 for x,target in zip(bases,rhs):
  v=x[:]
  for _ in range(2):
   for b in orth:
    s=dot(b,v);v=[a-s*y for a,y in zip(v,b)]
  r=math.hypot(*v);diags.append(r)
  if r<1e-11*math.hypot(*x):continue
  b=[a/r for a in v];orth.append(b)
  s=(target-sum(a*z for a,z in zip(x,w)))/dot(b,x)
  w=[a+s*y for a,y in zip(w,b)]
 err=max(abs(sum(a*z for a,z in zip(x,w))-target)for x,target in zip(bases,rhs))
 print('fit',diags,err,sum(map(abs,w)),flush=True)
 Path('fit.json').write_text(json.dumps([jobs,rows,diags,err,[[x.real,x.imag]for x in w]]))
def panels():
 rng=random.Random(197234)
 for m in [15,14,13,11,7,0,16]:
  jobs=[]
  for a,b,c,v in itertools.product(range(5),repeat=4):
   if m in [14,13,11,7]and [a,b,c,v][[14,13,11,7].index(m)]:continue
   if m==0 and (a or c):continue
   x,y,z=[rng.uniform(-math.pi,math.pi) for j in range(3)]
   h=z if m==16 else 0
   jobs.append(launch(a,b,c,v,m if 0<m<16 else 15,h,h+.181,x,y,g=.032 if m else 0))
  yield m,jobs
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as t,gzip.GzipFile('data.gz','wb',mtime=0,compresslevel=3)as fp:
  exe=t+'/sim';sp.run(['c++','-std=c++17','-O3','apart.cpp','-o',exe],check=True)
  fit()
  with ThreadPoolExecutor(3)as pool:
   for m,jobs in panels():
    for k,rows in enumerate(pool.map(sim,[jobs[i:i+10]for i in range(0,len(jobs),10)])):
     fp.write((json.dumps([m,jobs[10*k:10*k+10],rows])+'\n').encode())
     if k%10==0:print(m,k,flush=True)
