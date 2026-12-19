import sys,numpy as np
sys.path.insert(0,'../../round600/abelian')
from bands import spectrum,make
_,h1,h2=spectrum(np.sqrt)
m2=min(h2);b=min(h1)
D=(2*np.eye(5)-np.roll(np.eye(5),1,0)-np.roll(np.eye(5),-1,0))/8
G=D+2*m2*np.eye(5)
K=.5*(D-G@np.linalg.pinv(D)@G)
L=b/4-(b/2+m2)**2/(b-4*m2)
U=K+L*np.eye(5)
if __name__=='__main__':
 print('eigs',h1,h2,'mu b L',m2,b,L)
 print(U)
 print('eig',np.linalg.eigvalsh(U))
 for m in range(1,6):
  p=np.ones(m)/m
  print(m,'lambda',5*p@U[:m,:m]@p/4)
