from pathlib import Path
s=Path('../../round641/native/pencil.py').read_text()
s=s[:s.index(' g=np.random.default_rng')]+'''
 for om in ([.403,.405,.406,.407,.409,.411,.412,.413] if wk==1 else [.63]):
  u=np.zeros((L,len(jj),k),complex)
  u[:,N]=r[:,None]*(1-r[:,None]/24)*np.exp(-r[:,None]/30)*(np.ones(25)@C)
  u=u.ravel()/np.linalg.norm(u)
  z0=1j*om+1e-6
  try:
   z=newton(fun,z0,x1=z0+1e-7,tol=2e-11,maxiter=14)
   xx,yy=fun(z,True)
  except Exception as exc:print('failed',om,flush=True);continue
  xx=xx@C.T
  pr=np.linalg.norm(xx[:,N].mean(1))*5/np.linalg.norm(xx)
  print('pole',family,wk,R,N,w,om,z.real,z.imag,pr,flush=True)
  if pr>.5:
   np.savez_compressed(f's{family}_{wk}_{R}_{N}_{z.imag:.6f}.npz',r=r,x=xx/np.linalg.norm(xx),w=w,z=z)
'''
s=s.replace(' N=4;',' N=NN;').replace('B={j:C.T@mat(j)@C','B={j:C.T@(mat(j)+np.eye(25)*(2-2*np.cos(2*np.pi*wk/5))/8)@C')
s=s.replace("for j in jj}","for j in A}").replace("range(-2*N,2*N+1)","range(-8,9)")
exec(s)
if __name__=='__main__':
 NN=int(sys.argv[1]);wk=int(sys.argv[2])
 solve_case((int(sys.argv[3]),.05,1,int(sys.argv[4]),0))
