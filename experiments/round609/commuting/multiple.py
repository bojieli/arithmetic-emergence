from equilibrium import *
import contextlib,io
from pathlib import Path
src=Path('poles.py').read_text().split(' pin=')[0].replace("d=np.load(f'{label}_{mode}_{N}_500.npz')","d=np.load(f'{label}_{mode}_{min(N,5)}_500.npz')").replace(" G=lap", """ if N>5:
  X=np.pad(X,[(0,0),(0,2*N+1-X.shape[1]),(0,0)])
  with contextlib.redirect_stdout(io.StringIO()):X=mix.solve(X,r,w,h,N)
 G=lap""")
exec(src+'''
 for start in [.775,.783,.79,.798,.806,.814]:
  try:
   z=newton(fun,.005+1j*start,x1=.0051+1j*start,tol=1e-9,maxiter=18)
   print('pole',label,mode,N,L,start,z,flush=True)
  except Exception as e:print('failed',label,mode,N,L,start,e,flush=True)
''')
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(3) as pool:list(pool.map(solve_pole,[(f,'solo',N,400) for N in [5,6,7] for f in ['mixed','pure']]))
