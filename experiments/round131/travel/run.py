from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess as sp,cmath,math,json,tempfile
def read(z):
 return 3*round(5*cmath.phase(z*z)/math.tau)%5 if abs(z)>1e-12 else None
def calc(job):
 d,q,a,b,sign,law,g=job
 raw=sp.check_output([exe,*map(str,job)],text=True)
 rows=[]
 for line in raw.splitlines():
  n,o,peak,rms,lag,amp,x,y,X,Y,u,v=map(float,line.split())
  z=complex(x,y);w=complex(X,Y);r=complex(u,v)
  rows.append(dict(n=n,order=o,peak=peak,rms=rms,lag=lag,amp=amp,z=[x,y],w=[X,Y],ref=[u,v],neut=read(z),clock=read(w),target=q*a*b%5 if g else None,err=abs(z/r-1)if g else None))
 assert len(rows)==4
 f=rows[-1];print(job,f['neut'],f['clock'],f['target'],f['rms'],f['lag'],f['err'],abs(complex(*f['w'])),flush=True)
 return [job,rows]
jobs=[(d,q,2,b,s,law,g)for d in (4,8,16,32) for b in (1,2) for q,s,law,g in [(1,1,1,.001),(1,0,1,.001),(1,1,0,.001)]+([(1,-1,1,.001),(0,1,1,.001),(1,1,1,0)] if d<32 else [])]
with tempfile.TemporaryDirectory()as t:
 exe=t+'/run'
 sp.run(['c++','-std=c++17','-O3','move.cpp','-o',exe],check=True)
 with ThreadPoolExecutor(4)as pool:out=list(pool.map(calc,jobs))
Path('results.json').write_text(json.dumps(out))
