import numpy as np,sys,glob
sys.path.insert(0,'../../round486/mixed')
import mixed as mix
from mixed import *
old=mix.M
alt=4*np.eye(n)
for i,p in enumerate(sub):
 x0,y0=divmod(p,5)
 for s in [-2,2]:
  alt[i,lookup[5*((x0+s)%5)+y0]]-=1
  alt[i,lookup[5*x0+(y0+s)%5]]-=1
alt/=8
def replace(z):
 mix.M=lambda j:old(j) if j%5 else (1-z)*old(j)+z*alt
from pathlib import Path
exec(Path('../../round571/sensitivity/finite.py').read_text().split('def solve(X')[1].split('def solve_case')[0].join(['def solve(X','']))
def trial(job):
 f,L,N=job
 try:
  data=np.load(f)
  X,r,w=data['A'][:L,:2*N+1],data['r'][:L],float(data['w'])
  tag='pure' if f.endswith('1.npz') else 'weak' if w>.4 else 'mixed'
  F=np.array([0]+[j for j in range(1,N+1) for _ in range(2)])[None,:,None]**2
  Q=2*w*.5*np.sum(weights*F*X**2*r[:,None,None]**2)
  replace(0)
  X,w,_=solve(X,r,w,1,Q)
  norm=lambda x:np.sqrt((weights*x[0,1:3]**2).sum())
  w0=w;b=norm(X)
  U=X.copy()
  for z in (1.,):
   replace(z)
   try:Y,a,it=solve(X,r,w,1,Q)
   except Exception:
    for t in np.linspace(.1,1,10):
     replace(t)
     X,w,it=solve(X,r,w,1,Q)
    Y,a=X,w
   delta=np.linalg.norm((Y[:,1:3]-U[:,1:3])*r[:,None,None])/np.linalg.norm(U[:,1:3]*r[:,None,None])
   print(tag,L,N,z,w0,a,1e6*(a/w0-1),norm(Y)/b,delta,it,flush=True)
   np.savez_compressed(f'alt_{tag}_{L}_{N}.npz',r=r,A=Y,w=a)
 except Exception as exc:print('failed',job,exc,flush=True)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 files=sorted(glob.glob('../../round494/moving/raw*.npz'))
 with ProcessPoolExecutor(3) as pool:list(pool.map(trial,[(f,L,N) for L,N in [(500,3),(1000,4)] for f in files]))
