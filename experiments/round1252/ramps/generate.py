from pathlib import Path
import numpy as np, subprocess,tempfile,io
from concurrent.futures import ThreadPoolExecutor
from scipy.special import erf
base=Path('../../round1249/exact')
src=Path('../../round1242/binding')
prev=Path('../../round1244/cycle')
c=np.sqrt(.95)
ramps=[24,48,96,144,192,224]
def step(t,d):
 x=np.clip(t/d,0,1)
 return x**3*(10-15*x+6*x*x)
def integral(t,d):
 x=np.clip(t/d,0,1)
 return d*x**4*(2.5-3*x+x*x)+np.maximum(0,t-d)
def delta(t,d):return integral(t-112,d)-integral(t-368,d)
def cases():
 for h in [1,.5,.25]:
    for d in [0]+ramps:
        for kind in ['reduced','native']:
            for b in ([.02,-.02] if d else [0]):yield h,d,kind,b
def file(key):return Path('data')/('_'.join(map(str,key))+'.npz')
def solve(case):
 h,d,kind,b=case
 T=896 if b else 928
 r=h*np.arange(1,int(np.ceil((c*T+86)/h))+1)
 R,U,F,G=np.loadtxt(base/'profile.txt').T
 w,v,*_=np.loadtxt(base/'params.txt')
 f,g,m=[np.interp(r,R,y) for y in [F,G,U]]
 shift=b*c/2/r*delta(r/c,d or 96)
 rate=b*c/2/r*(step(r/c-112,d or 96)-step(r/c-368,d or 96))
 with tempfile.NamedTemporaryFile() as tmp:
  np.savetxt(tmp.name,np.c_[f,g,-m,w+r*0,v+r*0,shift,rate])
  if kind=="reduced":data=subprocess.check_output([Path(root)/"five",*map(str,[h,4,T])],input=Path(tmp.name).read_bytes())
  else:data=subprocess.check_output([exe,*map(str,[h,4,T,16,.08,1,1,tmp.name])])
 a=np.genfromtxt(io.BytesIO(data),delimiter=',',names=True)
 np.savez_compressed(file(case),q=a)
 print(case,flush=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory(dir='.') as root:
    subprocess.run(["clang++","-std=c++17","-O3","-ffast-math","-mcpu=native","../../round1251/stationary/five.cpp","-o",Path(root)/"five"],check=True)
    exe=Path(root)/'shell'
    subprocess.run(['clang++','-std=c++17','-O3','-ffast-math','-mcpu=native','-I',src,prev/'shell.cpp','-o',exe],check=True)
    with ThreadPoolExecutor(4) as p:list(p.map(solve,cases()))
