from pathlib import Path
s=Path('poles.py').read_text().split(' pin=')[0].replace('  return 1/(v@x)','''  if save:
   a=(x.reshape(L,d)@T.T).reshape(X.shape)
   mag=(weights*abs(a)**2).sum((0,2))*np.r_[1,np.ones(N*2)*2]
   print('pole',label,mode,N,L,start,z,'weights',(mag/mag.sum()).round(5),flush=True)
  return 1/(v@x)''')
exec(s+'''
 for start in [complex(.005,.799),complex(.005,.02),complex(.005,-.799)]:
  save=False
  try:
   z=newton(fun,start,x1=start+.00001,tol=1e-10,maxiter=24)
   save=True;fun(z)
  except Exception as e:print('failed',label,mode,N,L,start,e,flush=True)
''')
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(3) as pool:list(pool.map(solve_pole,[(f,'solo',N,L) for N,L in [(4,400),(5,500),(4,750)] for f in ['mixed','pure']]))
