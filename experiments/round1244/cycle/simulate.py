from pathlib import Path
import numpy as np, subprocess,tempfile
from concurrent.futures import ThreadPoolExecutor
base=Path('../../round1240/ground')
src=Path('../../round1242/binding')
c=np.sqrt(.95)
def step(t):
 x=np.clip(t/96,0,1)
 return x**3*(10-15*x+6*x*x)
def integral(t):
 x=np.clip(t/96,0,1)
 return 96*x**4*(2.5-3*x+x*x)+np.maximum(0,t-96)
def delta(t):return integral(t-112)-integral(t-368)
def solve(case):
 h,d,kind,b=case
 T=768 if b else 800
 r=h*np.arange(1,int(np.ceil((c*T+86)/h))+1)
 if kind=='ground':
  R,U,F,G=np.loadtxt(base/'profile.txt').T
  w,v,*_=np.loadtxt(base/'params.txt')
  f,g,m=[np.interp(r,R,y) for y in [F,G,U]]
 else:
  from scipy.special import erf
  w,v=.4156269377774534,.3594356706798569
  f=g=.08*np.exp(-.5*(r/16)**2)
  m=.5*(w*w+v*v)*.08**2*np.sqrt(np.pi)*16**3*erf(r/16)/(4*.95*r)
 shift=b*c/2/r*delta(r/c)
 rate=b*c/2/r*(step(r/c-112)-step(r/c-368))
 name='_'.join(map(str,case))
 with tempfile.NamedTemporaryFile() as file:
  np.savetxt(file.name,np.c_[f,g,-m,w+r*0,v+r*0,shift,rate])
  data=subprocess.check_output(['./shell',*map(str,[h,d,T,16,.08,1,1,file.name])])
 Path('data',name+'.csv').write_bytes(data)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 s=(src/'branch.cpp').read_text().replace('double r=i*h,F=', 'double shift=0,rate=0,r=i*h,F=').replace('%lf%lf%lf%lf%lf",&F,&G,&phi,&w,&v)!=5','%lf%lf%lf%lf%lf%lf%lf",&F,&G,&phi,&w,&v,&shift,&rate)!=7').replace('mean*phi+F','mean*phi+shift+F').replace('r*(w*F','r*(rate+w*F')
 assert '!=7' in s and 'rate+w*F' in s
 Path('shell.cpp').write_text(s)
 subprocess.run(['clang++','-std=c++17','-O3','-ffast-math','-mcpu=native','-I',src,'shell.cpp','-o','shell'],check=True)
 with ThreadPoolExecutor(5) as p:list(p.map(solve,[(h,d,k,b) for h,d in [(1,4),(.5,4),(1,8),(.25,4)] for k in ['ground','gauss'] for b in [0,.02,-.02]]))
