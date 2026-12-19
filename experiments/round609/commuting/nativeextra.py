from pathlib import Path
exec(Path('native.py').read_text().split("exec(s+")[0])
s=s.replace("u[:,1:3]=X[:,1:3];u[:,2]*=-1","""Y=np.sqrt(np.sum(X[:,1:3]**2*weights,axis=(1,2)))
 v2,V2=np.linalg.eigh(W[:,None]*mix.M(2)/W)
 vec=(V2[:,ik]/W)
 u[:,3]=Y[:,None]*vec.real;u[:,4]=Y[:,None]*vec.imag""").replace("pure,alt,N,L=job","pure,ik=job;alt=0;N=4;L=290")
exec(s+"""
 save=False
 for start in 2*w-np.sqrt(v2[ik])*np.array([.94,.965,.99]):
  try:
   z=newton(fun,.000006+1j*start,x1=.000008+1j*start,tol=1e-10,maxiter=20)
   print(label,ik,start,z,flush=True)
  except Exception as exc: print('failed',label,ik,exc,flush=True)
""")
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(3) as pool:list(pool.map(run,[(p,i) for i in [0,3,1,4,2] for p in [0,1]]))
