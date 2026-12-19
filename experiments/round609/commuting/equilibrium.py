from weak import *
sys.path.insert(0,'../../round486/mixed')
import mixed
from scipy.interpolate import CubicSpline
from pathlib import Path
from scipy import sparse as sp
from functools import lru_cache
n=3
weights=np.array([1,2,2])
lookup=np.array([0,1,2,2,1])
neutral=np.array([[2,-2,0],[-1,2,-1],[0,-1,1]])/8
@lru_cache(None)
def M(j):
 return neutral if j%5==0 else np.eye(n)*(m2 if j%5 in [1,4] else b)
mixed.weights=weights;mixed.n=n;mixed.M=M
kernel=mixed.kernel;lap=mixed.lap
src=Path('../../round571/sensitivity/finite.py').read_text().split('def solve(X')[1].split('def solve_case')[0]
exec('def solve(X'+src.replace('1e-9','1e-10'))
def base(tag,N=4,h=.5,R=500):
 f=sorted(Path('../../round494/moving').glob('rawm*'))[{'mixed':0,'pure':1,'weak':2}[tag]]
 d=np.load(f);w=float(d['w'])
 r=np.arange(h/2,R,h)
 X=CubicSpline(np.r_[-d['r'][:2][::-1],d['r']],np.concatenate([d['A'][:2][::-1],d['A']]))(r)
 W=np.array([1]+[2]*12)/25
 F=np.array([0,1,1,4,4,9,9,16,16])[None,:,None]**2
 F=np.sqrt(F)
 Q=2*w*h*np.sum(W*F*X**2*r[:,None,None]**2)*5
 Y=np.zeros((len(r),2*N+1,3))
 Y[:,0]=np.sum(W*X[:,0],axis=1)[:,None]
 Y[:,1]=np.sqrt(np.sum(W*X[:,1:3]**2,axis=(1,2)))[:,None]
 return r,Y,w,Q
def run(job):
 tag,mode,N,R=job
 r,Y,w,Q=base(tag,N,R=R)
 if mode=='solo':Y[:,1]*=np.array([np.sqrt(5),0,0])
 try:
  X,omega,it=solve(Y,r,w,1,Q)
  assert abs(X[:,1]).max()>1e-3
  file=f'{tag}_{mode}_{N}_{R}.npz'
  np.savez_compressed(file,r=r,A=X,w=omega,Q=Q)
  print(file,w,Q,omega,(omega/w-1)*1e6,X[0,:3],it,flush=True)
 except Exception as e:print('failed',job,e,flush=True)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(3) as pool:list(pool.map(run,[(tag,mode,N,R) for N,R in [(4,500),(5,500),(3,250)] for mode in ['uniform','solo'] for tag in ['mixed','pure','weak']]))
