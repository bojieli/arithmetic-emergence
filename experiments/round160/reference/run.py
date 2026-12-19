import subprocess as sp,tempfile,math,gzip,json,time,random
from pathlib import Path
D=math.tau/5
rng=random.Random(41823)
alpha=[rng.uniform(-math.pi,math.pi)for i in range(3)]
beta=[rng.uniform(-math.pi,math.pi)for i in range(5)]
def jobs():
 for b in (2,0,1,3,4):
  for a in [2,1,0]:
   for sign in (1,-1):
    yield 'pair',sign*a%5,b,.032,1e-11,alpha[a],beta[b]
 for a,b in [(2,2),(3,2),(2,-1),(-1,2),(-1,-1)]:
  yield 'control',a,b,0 if a>=0 and b>=0 else .032,1e-11,alpha[2],beta[2]
 yield 'drift',3,2,.032,1e-11,alpha[2],beta[2]+D
 for a,b,p in [(2,2,beta[2]),(3,2,beta[2]-2*D),(3,2,beta[2])]:
  yield 'clean',a,b,.001,0,alpha[2],p
 for a,b in [(3,-1),(-1,2),(-1,-1)]:
  yield 'omission',a,b,.032,1e-11,alpha[2],beta[2]
 for a,p in [(2,.619),(3,.619+.817)]:
  yield 'common',a,2,.032,1e-11,p,p-4*D
J=list(jobs())
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as tmp:
  exe=tmp+'/send'
  sp.run(['c++','-O3','-std=c++17','send.cpp','-I../../round143/delivery','-o',exe],check=True)
  for i in (range(39,44) if "extra" in __import__("sys").argv else range(44)):
   typ,a,b,g,n,x,y=J[i]
   start=time.monotonic()
   args=(8,1,a,b,1,1,g,120,.15,1,19.5,n,102453+2591*i,x,y)
   rows=[list(map(float,l.split()))for l in sp.check_output([exe,*map(str,args)],text=True).splitlines()]
   assert all(len(r)==366 for r in rows)and abs(rows[-1][0]-29.4)<1e-10
   Path(f'j{i}.gz').write_bytes(gzip.compress(json.dumps([J[i],rows]).encode(),mtime=0))
   print(i,J[i],time.monotonic()-start,flush=True)
