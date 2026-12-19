from pathlib import Path
s=Path('weaktest.py').read_text().split('\nexec(s)')[0]
exec(s)
s=s[:s.index(' intro=')]+'''
 A0=np.stack([A[j] for j in jj],axis=1)
 J=kernel(X)[1]
 Force=np.stack([J[j][:,lookup] if j>=0 else J[-j][:,lookup].conj() for j in jj],axis=1)
 velocity=-1j*np.sin(w*jj*dt)/dt
 gradient=lambda u:np.gradient(u,h,axis=0,edge_order=2)
 intro=[(2,o) for o in ({.05:[.00006,.00009],.025:[.000083,.000117],.1:[.00004,.00006],.001:[.00009,.000123]}[dt])]
'''+s[s.index(' for mode,om in intro:'):]
s=s[:s.index('  name=f')]+'''
  E=np.sum(.5*abs(A0*velocity[None,:,None])**2+.5*abs(gradient(A0))**2+.25*(A0.conj()*Force).real,axis=(1,2))*r**2
  dA=xx/r[:,None,None]
  dE=np.sum((A0*velocity[None,:,None]).conj()*dA*dd[None,:,None]+gradient(A0).conj()*gradient(dA)+Force.conj()*dA,axis=(1,2))*r**2
  ratios=[abs(2*coeff[-1]*np.sum(dE[r<R0])/np.sum(E[r<R0])) for R0 in (50,100,150)]
  print('rate',dt,z,abs(coeff[-1]),ratios,flush=True)
'''
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(2,dt,1,380,0) for dt in [.05,.025,.1,.001]]))
