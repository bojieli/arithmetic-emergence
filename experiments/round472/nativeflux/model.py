import numpy as np
from balance import coeff,M
for w in [.394591845,.4089,.412]:
 d=np.load(f'fine_{w}_4.npz');r,X=d['r'],d['X'];h=r[1]-r[0]
 A=X[-1]@coeff(4).T
 U=[]
 for j in range(2,5):
  mu,W=np.linalg.eigh(M(2*j))
  klocal=(j*w)**2-mu*X[-1,:,0].mean()**2
  assert not np.any((klocal>0)&((j*w)**2<mu))
  z=np.exp(2j*np.arcsin(h*np.sqrt(klocal+0j)/2))
  U.append(8*np.pi/5*j*w*np.sum(z.imag/h*abs((A[:,j]@W)*r[-1])**2))
 print(w,U,'Tω/P',-5*(U[1]/3+U[2]/4)/sum(U), 'IFω/P', (U[0]-2*U[1]/3-U[2]/4)/sum(U))
