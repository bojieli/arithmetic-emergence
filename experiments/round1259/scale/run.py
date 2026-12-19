from pathlib import Path
import sys,io,subprocess,tempfile,numpy as np
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'../../round1249/exact')
import exact
exec(Path('../../round1244/cycle/simulate.py').read_text().split('def solve')[0])
def delay(t,lag):return .01*(delta(t)+delta(t-lag))
def drive(t,lag):return .01*(step(t-112)-step(t-368)+step(t-112-lag)-step(t-368-lag))
def path(key):return Path('data')/('_'.join(map(str,key))+'.npz')
def generate(key):
 scale,mode,h,lag,s=key
 T=3072 if s else 3104
 r=h*np.arange(1,int(np.ceil((c*T+86)/h))+1)
 R,U,F,G=profiles[scale]
 w,v=freqs[scale]
 f,g,m=[np.interp(r,R,y,right=0) for y in [F,G,U]]
 m[r>R[-1]]=R[-1]*U[-1]/r[r>R[-1]]
 shift=s*c*.5/r*delay(r/c,lag);rate=s*c*.5/r*drive(r/c,lag)
 buf=io.BytesIO();np.savetxt(buf,np.c_[f,g,-m,w+r*0,v+r*0,shift,rate])
 if mode=='full':
  with tempfile.NamedTemporaryFile() as fp:
   fp.write(buf.getvalue());fp.flush()
   raw=subprocess.check_output(['./full',*map(str,[h,4,T,16,.08,1,1,fp.name])])
 else:raw=subprocess.check_output(['./five',*map(str,[h,4,T])],input=buf.getvalue())
 a=np.genfromtxt(io.BytesIO(raw),delimiter=',',names=True)
 assert len(a)==2*T+1 and np.isfinite(a.view('f8')).all()
 columns=['t','ar','ai','br','bi','dar','dai','dbr','dbi','non','inner','total']
 z=np.rec.fromarrays([a[x] for x in columns],names=columns)
 np.savez_compressed(path(key),q=z)
 print(key,flush=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 profiles={};freqs={}
 for scale in [.8,1.2]:
  sol=exact.equilibrium(scale=scale)
  r=exact.r0
  f,g,u=exact.evaluate(sol,r)
  profiles[scale]=(r,u,f,g);freqs[scale]=exact.freq(sol)
  print(scale,freqs[scale],f[0],g[0],u[0],flush=True)
 for mode,file in [('full','../../round1244/cycle/shell.cpp'),('five','../../round1251/stationary/five.cpp')]:
  if len(sys.argv)==1:subprocess.run(['clang++','-std=c++17','-O3','-ffast-math','-mcpu=native','-I',src,file,'-o',mode],check=True)
 jobs=[]
 for h in [1,.5]:
  for mode in ['five','full']:
   for scale in [.8,1.2]:
    lags=[0,360,720] if len(sys.argv)==1 else [float(sys.argv[1 if scale==.8 else 2])]
    for lag in lags:
     for s in ([0,-1,1] if not lag else [-1,1]):jobs.append((scale,mode,h,lag,s))
 with ThreadPoolExecutor(5) as pool:list(pool.map(generate,jobs))
