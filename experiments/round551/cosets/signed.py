import numpy as np
exec(open('enumerate.py').read().split('out=[]')[0])
for tilt in [None,0,1,2,3,4]:
 if tilt is None:
  U=A;proj=enc
 else:
  U=A[A[:,2]==0]
  proj=lambda v:((v[...,0]%5)*25+(v[...,1]%5)*5+(v[...,3]-tilt*v[...,2])%5)
 n=len(U);I=np.eye(n)
 M=sum(I-I[proj(mul(U,g))] for g in G)/8
 assert np.allclose(M,M.T)
 eig=np.linalg.eigvalsh(M)
 print('tilt',tilt,n,'slope range',np.sqrt(1+eig[[0,-1]]),'first mass^2',eig[1])
 rng=np.random.default_rng(551)
 # actual finite squares on the extended group, compare energy to symbol
 errs=[]
 for k in (.12,.6):
  for h in (.1,.05,.025):
   field=rng.normal(size=n)+1j*rng.normal(size=n)
   delta=(np.exp(5j*k*h)-1)*field/(5*h)
   coord=np.vdot(delta,delta).real+sum(np.linalg.norm(delta-delta[proj(mul(U,g))])**2 for g in G)/16
   symbol=np.vdot(field,(I+M)@field).real*(2*np.sin(2.5*h*k)/(5*h))**2
   errs.append(abs(coord/symbol-1))
 assert max(errs)<1.e-12
 print('square errors',max(errs))
