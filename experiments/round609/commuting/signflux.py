from pathlib import Path
s=Path('signed.py').read_text().split(' roots=[]')[0].replace("A={j:", "A={j:")
s=s.replace("  return 1/(u.conj()@x)", """  if save:
   X=x.reshape(L,d)
   flux=np.imag(np.exp(2j*np.arcsin(h*k/2)))*abs(X[-1])**2/h
   action=(w*jj-z.imag)*h*np.sum(abs(X)**2,axis=0)
   print('balance',label,p,q,N,L,b,z,'rate',-flux.sum()/(2*action.sum()),'peak signed',jj[abs(action).argmax()],action.sum()/np.sum(abs(action)),'flux',[(j,round(float(v/flux.sum()),5)) for j,v in zip(jj.tolist(),flux) if abs(v/flux.sum())>1e-6],flush=True)
  return 1/(u.conj()@x)""")
s=s.replace(' z=np.load',' z=np.load').replace(' w=float',' w=float')
exec(s+"""
 for b,guess in ([(2,.209095),(3,1.767861),(1,.789125)] if p==0 else [(-2,-.453766),(3,1.523189)]):
  save=False
  u=np.zeros((L,d),complex);u[:,b+N]=r*A[1];u=u.ravel()
  if label=='weak':
   guess=w*b+(guess-.395391*b)*1.04
  try:
   z=newton(fun,3e-6+1j*guess,x1=.000004+1j*guess,tol=1e-11,maxiter=20)
   save=True;fun(z)
  except Exception as exc:print('failed',job,b,exc)
""")
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(3) as pool:list(pool.map(search,[(label,1,p,0,N,L) for p in [0,1] for N,L in [(4,300),(5,500),(6,500),(8,800)] for label in ['mixed','weak']]))
