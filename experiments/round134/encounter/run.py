from concurrent.futures import ThreadPoolExecutor
import tempfile,subprocess as sp,json,math,cmath
from pathlib import Path
def read(v,t=1e-12):return None if abs(v)<=t else 3*round(5*cmath.phase(v*v)/math.tau)%5
def calc(job):
 d,q,a,b,sign,law,g,L,amp=job
 ans=q*a*b%5 if min(a,b)>=0 and g else None
 lines=sp.check_output([exe,*map(str,job)],text=True).splitlines()
 out=[]
 for line in lines:
  n,peak,x,y,z,w,mag,pos=map(float,line.split())
  out.append(dict(t=n*.2/d,peak=peak,Z=[x,y],C=[z,w],mass=mag,pos=pos,zn=read(complex(x,y)),clk=read(complex(z,w)),want=ans))
 assert len(out)==5
 v=out[3]
 print(job,ans,v['zn'],v['clk'],abs(complex(*v['Z'])),abs(complex(*v['C'])),v['pos'],flush=True)
 return [job,out]
def build(exe):
 sp.run(['c++','-std=c++17','-O3','-I../../round131/travel','encounter.cpp','-o',exe],check=True)
if __name__=='__main__':
 jobs=[(8,1,a,b,1,1,.001,40,.15)for a in range(-1,5)for b in range(-1,5)]
 jobs +=[(8,1,a,b,1,1,g,40,amp)for a in range(5)for b in range(5)for g,amp in [(0,.15),(.001,0)]]
 jobs +=[(8,q,2,b,1,1,.001,40,.15)for b in range(5)for q in [-1,0]]
 jobs +=[(d,1,2,b,sign,1,.001,L,.15)for b in [0,1,2]for d,L,sign in [(4,40,1),(16,40,1),(8,80,1),(8,40,-1),(8,40,0)]]
 with tempfile.TemporaryDirectory()as t:
  exe=t+'/run';build(exe)
  with ThreadPoolExecutor(4)as pool:out=list(pool.map(calc,jobs))
 Path('results.json').write_text(json.dumps(out,indent=1))
