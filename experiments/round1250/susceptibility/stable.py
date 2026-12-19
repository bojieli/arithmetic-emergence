from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np,subprocess,io
c=np.sqrt(.95);base=Path('../../round1249/exact')
R,U,F,G=np.loadtxt(base/'profile.txt').T
w,v,C,*_=np.loadtxt(base/'params.txt')
def S(t,d=96):
 z=np.clip(t/d,0,1)
 return z**3*(10-15*z+6*z*z)
def I(t,d=96):
 z=np.clip(t/d,0,1)
 return d*z**4*(2.5-3*z+z*z)+np.maximum(0,t-d)
def shift(t,d=96,l=256):return I(t-112,d)-I(t-112-l,d)
def run(p):
 h,div,T=p;n=int(np.ceil((c*T+100)/h))
 r=np.arange(1,n+1)*h
 a,b,u=[np.interp(r,R,y,right=0) for y in (F,G,U)]
 u[r>1024]=C/r[r>1024]
 buf=io.BytesIO()
 np.savetxt(buf,[[w,v]])
 np.savetxt(buf,np.c_[1-u,a,b,.5*c*shift(r/c),.5*c*(S(r/c-112)-S(r/c-368))])
 src=subprocess.check_output(['./stable',*map(str,p)],input=buf.getvalue())
 y=np.loadtxt(src.splitlines())
 assert len(y)==2*T+1 and np.isfinite(y).all()
 np.savez_compressed(f's_{h}_{div}_{T}.npz',y=y)
 print(p,flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(2) as pool:list(pool.map(run,[(.125,4,768),(.5,4,768),(.25,4,768),(.5,8,768),(1,4,4096),(.5,4,4096)]))
