import subprocess as sp,tempfile,math,gzip,json,random
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
D=math.tau/5
rng=random.Random(162042)
J=[];panels=[]
def block(a,b,g):
 x,y,u,v=[rng.uniform(-math.pi,math.pi)for _ in range(4)]
 def entry(j,q):
  i=len(J)
  J.append([((-1)**j*a)%5 if a>=0 else -1,b,g,x+u*j,y+v*j+D*q*j*(j-1)/4,782003+1777*i])
  return i
 base=[entry(0,0),entry(1,0)]
 panels.append([a,b,g,base+[entry(2,0)],base+[entry(2,1),entry(3,1)]])
for a,b,g in [(2,-1,.032),(-1,2,.032),(2,2,0)]+[(a,b,.032)for b in [2,1,4,3,0]for a in [2,3,1,4,0]]:block(a,b,g)
def one(i):
 a,b,g,x,y,seed=J[i]
 args=(8,1,a,b,1,1,g,120,.15,1,19.5,1e-11,seed,x,y)
 r=[list(map(float,l.split()))for l in sp.check_output([exe,*map(str,args)],text=True).splitlines()]
 assert len(r)==1 and len(r[-1])==366 and abs(r[-1][0]-29.4)<1e-9
 return r[-1]
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as tmp:
  exe=tmp+'/send'
  sp.run(['c++','-O3','-std=c++17','../../round160/reference/send.cpp','-I../../round143/delivery','-o',exe],check=True)
  with ThreadPoolExecutor(3)as pool:
   with gzip.GzipFile('snapshots.gz','wb',mtime=0)as f:
    for i,row in enumerate(pool.map(one,range(len(J)))):
     f.write((json.dumps([J[i],row])+'\n').encode())
     print(i,flush=True)
