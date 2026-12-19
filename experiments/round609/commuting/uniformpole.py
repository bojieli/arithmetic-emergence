from equilibrium import *
from pathlib import Path
s=Path('poles.py').read_text().split(' pin=')[0].replace("d=np.load(f'{label}_{mode}_{N}_500.npz')","d=np.load(f'{label}_{mode}_{min(5,N)}_500.npz')").replace(" G=lap", """ X=X[:,:,:1]
 if N>5:
  import io,contextlib
  X=np.pad(X,[(0,0),(0,2*N+1-X.shape[1]),(0,0)])
  with contextlib.redirect_stdout(io.StringIO()):X=mix.solve(X,r,w,h,N)
 G=lap""")
s=s.replace('mix=mixed','''mix=mixed
n=1;weights=np.ones(1)
mix.n=n;mix.weights=weights
mix.M=lambda j:np.array([[float(M(j)[0,0]) if j%5 else 0.]])''')
exec(s+'''
 vals=[]
 for start in np.arange(.74,.912,.003):
  try:
   z=newton(fun,.00002+1j*start,x1=.000025+1j*start,tol=1e-10,maxiter=20)
   if min([abs(z-v) for v in vals]+[1.])<1e-7:continue
   vals.append(z)
   print('pole',label,mode,N,L,start,z,flush=True)
  except Exception:continue
''')
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(3) as pool:list(pool.map(solve_pole,[(f,'uniform',N,350) for N in [5,7] for f in ['mixed','pure','weak']]))
