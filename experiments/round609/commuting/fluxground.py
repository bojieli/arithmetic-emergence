from pathlib import Path
exec(Path('uniformpole.py').read_text().split('exec(s+')[0])
s=s.replace('  return 1/(v@x)','''  if save:
   Z=(x.reshape(L,d)@T.T)*np.r_[1,np.ones(2*N)*np.sqrt(2)]
   side=np.array([f-z.imag for f,m,V in F])
   flux=np.imag(np.diag(T@ghost(z)@T.conj().T))*abs(Z[-1])**2/h
   action=h*np.sum(abs(Z)**2,axis=0)*side
   norm=abs(action).sum()
   print(label,N,L,z,'predicted Re',-flux.sum()/(2*action.sum()),'action',action.sum()/norm,'out0,1,2,3,4,rest',np.round(np.r_[flux[0],flux[1],flux[3],flux[5],flux[7],flux.sum()-flux[[0,1,3,5,7]].sum()]/norm,13),'fraction j=3',flux[5]/flux.sum())
  return 1/(v@x)''')
exec(s.replace('-1.5*X[:,1:3]-r[:,None,None]*np.gradient(X[:,1:3],h,axis=0)','X[:,1:3]')+'''
 save=False
 start=2*w-(.0003 if label=="weak" else .0016)
 z=newton(fun,.00002+1j*start,x1=.000025+1j*start,tol=1e-12,maxiter=20)
 save=True;fun(z)
''')
for f in ['mixed','pure','weak']:
 for L in [300,600,1000]:solve_pole((f,'uniform',5,L))
