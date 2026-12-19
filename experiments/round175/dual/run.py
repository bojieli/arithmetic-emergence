from pathlib import Path
import subprocess as sp,tempfile,sys,json,gzip,math,random,time
def makejob(a,b,v,seed,m=11,g=.032):
 r=random.Random(seed)
 return [a,b,v,m,g,seed,*[r.uniform(-math.pi,math.pi) for _ in range(3)]]
def run(J):
 with tempfile.TemporaryDirectory()as tmp:
  exe=tmp+'/send'
  sp.run(['c++','-O3','-std=c++17','send.cpp','-o',exe],check=True)
  for name,(k,R,F),job,t in J:
   a,b,v,m,g,seed,alpha,beta,later=job
   args=(8,1,a,b,1,1,g,120,.15,1,R,1e-11,seed,alpha,beta,m,8.8,later-beta,40*t,a,v,1,k,F)
   start=time.monotonic()
   rows=[list(map(float,s.split()))for s in sp.check_output([exe,*map(str,args)],text=True).splitlines()]
   assert len(rows)==10*t-259 and all(len(y)==27 for y in rows)
   Path(name+'.gz').write_bytes(gzip.compress(json.dumps([job,[k,R,F],rows]).encode(),mtime=0))
   print(name,round(time.monotonic()-start,2),rows[34][5:7],rows[126][5:7],flush=True)
if __name__=='__main__':
 J=[('train%d%d'%(i,j),conf,makejob(*triple,175027+i),40)for i,triple in enumerate([(2,1,2),(1,0,0)])for j,conf in enumerate([(0,26.2,34),(.01,25.5,34)])]
 run(J)
