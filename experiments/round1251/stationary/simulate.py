from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,numpy as np,io
src=Path('../../round1242/binding')
prev=Path('../../round1244/cycle')
exec((prev/'simulate.py').read_text().split('def solve')[0])
def solve(case):
 h,d,model,b=case
 T=768 if b else 800
 r=h*np.arange(1,int(np.ceil((c*T+86)/h))+1)
 base=Path('../../round1240/ground' if model=='check' else '../../round1249/exact')
 R,U,F,G=np.loadtxt(base/'profile.txt').T
 w,v,C,*_=np.loadtxt(base/'params.txt')
 f,g,m=[np.interp(r,R,y) for y in [F,G,U]]
 m[r>R[-1]]=C/r[r>R[-1]]
 assert R[-1]>=r[-1]
 shift=b*c/2/r*delta(r/c);rate=b*c/2/r*(step(r/c-112)-step(r/c-368))
 a=np.c_[f,g,-m,w+r*0,v+r*0,shift,rate]
 if model=='native':
  with tempfile.NamedTemporaryFile() as tmp:
   np.savetxt(tmp.name,a)
   raw=subprocess.check_output(['./native',*map(str,[h,d,T,16,.08,1,1,tmp.name])])
 else:
  buf=io.BytesIO();np.savetxt(buf,a)
  raw=subprocess.check_output(['./five',*map(str,[h,d,T])],input=buf.getvalue())
 if model=='check':
  y=np.genfromtxt(io.BytesIO(raw),delimiter=',',names=True)
  ref=np.genfromtxt(f'../../round1248/feedbackclock/data/{h}_{d}_ground_{b}.csv',delimiter=',',names=True)
  gap=max(abs(y[k]-ref[k]).max() for k in y.dtype.names if k!='core')
  print(case,gap,flush=True);assert gap<1e-8
 else: Path('data','_'.join(map(str,case))+'.csv').write_bytes(raw)
if __name__=='__main__':
 import sys
 Path('data').mkdir(exist_ok=True)
 for srcfile,exe in [('five.cpp','five'),(prev/'shell.cpp','native')]:
  subprocess.run(['clang++','-O3','-std=c++17','-ffast-math','-mcpu=native','-I',src,srcfile,'-o',exe],check=True)
 with ThreadPoolExecutor(4) as p:
  list(p.map(solve,[(h,4,'check',b) for h in [1,.5] for b in [0,-.02,.02]]))
  if len(sys.argv)==1:list(p.map(solve,[(h,d,m,b) for h,d in [(1,4),(1,8),(.5,4),(.25,4)] for m in ['reduced','native'] for b in [0,.02,-.02]]))
