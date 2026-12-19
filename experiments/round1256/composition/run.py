from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np,subprocess,io
base=Path('../../round1249/exact')
exec(Path('../../round1244/cycle/simulate.py').read_text().split('def solve')[0])
base=Path('../../round1249/exact')
def delay(t,lag):return .01*(delta(t)+delta(t-lag))
def drive(t,lag):return .01*(step(t-112)-step(t-368)+step(t-112-lag)-step(t-368-lag))
def path(k,h,lag,s,T):return Path(k)/Path(f'data/{h}_{lag}_{s}_{T}.npz')
def solve(case):
 k,h,lag,s,T=case
 base=Path(k)
 dest=path(*case)
 if dest.exists():return
 r=h*np.arange(1,int(np.ceil((c*T+86)/h))+1)
 R,U,F,G=np.loadtxt(base/'profile.txt').T
 w,v,C,*_=np.loadtxt(base/'params.txt')
 f,g,m=[np.interp(r,R,y,right=0.) for y in [F,G,U]]
 m[r>R[-1]]=C/r[r>R[-1]]
 shift=s*c/2/r*delay(r/c,lag)
 rate=s*c/2/r*drive(r/c,lag)
 assert rate[-1]==0 and abs(shift[-1]*r[-1]-s*c*2.56)<1e-10
 buf=io.BytesIO();np.savetxt(buf,np.c_[f,g,-m,w+r*0,v+r*0,shift,rate])
 with tempfile.NamedTemporaryFile() as fp:
  fp.write(buf.getvalue());fp.flush()
  raw=subprocess.check_output([exe,*map(str,[h,4,T,16,.08,1,1,fp.name])])
 z=np.genfromtxt(io.BytesIO(raw),delimiter=',',names=True)
 assert len(z)==2*T+1 and np.isfinite(z.view('f8')).all()
 np.savez_compressed(dest,q=z)
 print(dest,flush=True)
def jobs():
 for h in [1,.5]:
  for k in ("21","12"):
   for lag in [0,360,720]:
    for s in [1,-1]:yield k,h,lag,s,3072
   yield k,h,0,0,3104
if __name__=='__main__':
 for k in ('12','21'):Path(k,'data').mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory(dir='.') as tmp:
  exe=Path(tmp)/'shell'
  subprocess.run(['clang++','-std=c++17','-O3','-ffast-math','-mcpu=native','-I',src,'../../round1244/cycle/shell.cpp','-o',exe],check=True)
  with ThreadPoolExecutor(4) as pool:list(pool.map(solve,jobs()))
