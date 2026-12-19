from pathlib import Path
s=Path('resonance.py').read_text().split(' z0=')[0]
s=s.replace(' pure,alt,N,L=job',' pure,alt,N,L=0,1,4,300\n delta,hh=job').replace(' data=np.load(f)',' if hh==.25:f="root_0.25_4.npz";L=600\n data=np.load(f)').replace(' replace(alt)',' replace(alt);w+=delta').replace('if N!=4 or L<500','if 1')
s=s.replace('  return 1/(v@x)','''  if save:
   y=x.reshape(L,d)@T.T
   parts=np.sum(abs(y.reshape(X.shape))**2*weights,axis=(0,2))*np.array([a[0]-z.imag for a in F])
   print('collision',hh,delta,w,z,2*np.pi/z.imag,w/z.imag,count,'action',(parts/np.abs(parts).sum()).round(6),'total',parts.sum()/np.abs(parts).sum(),flush=True)
  return 1/(v@x)''')
exec(s+'''
 save=False
 for sign in [1,-1]:
  z0=sign*.00010+1j*(.00905-.4*delta)
  try:
   z=newton(fun,z0,x1=z0*1.0001,tol=1e-11,maxiter=24)
   save=True;fun(z);save=False
  except Exception as e:print('failed',hh,delta,sign,e,flush=True)
''')
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 jobs=[(0,.25)]+[(d,.5) for d in [0,.0005,-.0005,.001,-.001,.002,-.002,.003]]
 with ProcessPoolExecutor(2) as pool:list(pool.map(run,jobs))
