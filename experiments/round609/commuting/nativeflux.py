from pathlib import Path
exec(Path('native.py').read_text().split('exec(s+')[0])
s=s.replace('  return 1/(v@x)','''  if save:
   Z=(x.reshape(L,d)@T.T)*np.repeat(np.r_[1,np.ones(2*N)*np.sqrt(2)],n)
   side=np.repeat(np.array([f-z.imag for f,m,V in F]),n)
   a=Z[-1]
   flux=np.imag(a.conj()*(T@ghost(z)@T.conj().T@a))*np.tile(weights,2*N+1)/h
   action=h*np.sum(abs(Z)**2,axis=0)*side*np.tile(weights,2*N+1)
   norm=abs(action).sum()
   flux=flux.reshape(2*N+1,n).sum(1)
   print(label,alt,N,L,z,'Re',-flux.sum()/(2*action.sum()),'signed',action.sum()/norm,'out0,1,2,3,4,rest',np.round(np.r_[flux[0],flux[1],flux[3],flux[5],flux[7],flux.sum()-flux[[0,1,3,5,7]].sum()]/norm,12),'fraction j=3',flux[5]/flux.sum(),flush=True)
  return 1/(v@x)''')
exec(s+'''
 save=False
 start=2*w-.002
 z=newton(fun,.000005+1j*start,x1=.000006+1j*start,tol=1e-12,maxiter=18)
 save=True;fun(z)
''')
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(run,[(f,0,N,L if f!=2 else 800) for N,L in [(4,500),(5,400)] for f in [0,1,2]]))
