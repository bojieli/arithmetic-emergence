import sys
sys.path.insert(0,'../../round649/formation')
from run import *
Y=coeff@A
F=np.repeat(np.eye(25),5,axis=0)*np.exp(2j*np.pi*z[:,None]/5)/np.sqrt(5)
l,V=np.linalg.eigh(F.conj().T@M@F)
def norm(t):
 t=t.real
 assert abs(t.mean())<1e-10
 return t/np.sqrt(np.mean(t*t))
with open('init.bin','wb') as f:
 idx.tofile(f)
 for X,R in [(A[0],A[1]),(Y,F@V[:,0]),(A[0],F@V[:,-1])]:
  norm(X).tofile(f);norm(R).tofile(f)
  print(np.sqrt(norm(R)@M@norm(R)/125))
