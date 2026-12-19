import numpy as np
for h,tags in [(.5,['1141-axial','1147-wide']),(2/3,['1159b-wide','1148-wide'])]:
 B=[]
 for tag in tags:
  q=np.load('../../round1166/shared/'+tag+'.npz')['q']
  j=np.rint(36-np.floor(.5*np.arange(3)/h+.5)).astype(int)
  omega=np.angle(q[0,j[0]]*q[2,j[2]].conj())/2
  k=np.angle(q[1,j[1]+1]*q[1,j[1]-1].conj())/(2*h)
  eps=1e-5
  bound=eps*(1/h+abs(k/omega))/(omega-eps)
  assert max(omega,abs(k*h))+eps<np.pi/2
  B.append(bound)
  print(tag,k,omega,k/omega,bound)
 print('mean upper bound',sum(B)/2)
