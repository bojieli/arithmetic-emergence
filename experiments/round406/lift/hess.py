import numpy as np
I=np.eye(25);x,z=np.indices((5,5)).reshape(2,-1)
U=I[5*((x+1)%5)+z];W=I[5*x+(x+z)%5]
def lap(j):
 A=W*np.exp(2j*np.pi*j/5)
 return (4*I-U-U.T-A-A.conj().T)/8
L=lap(0).real
D=I[5*x+(z+1)%5]
T=np.kron(np.eye(5),np.eye(5)-.8*np.cos(2*np.pi*np.subtract.outer(np.arange(5),np.arange(5))/5))
assert np.allclose(T@T,I)
Q=np.kron(np.eye(5),(np.cos(2*np.pi*np.subtract.outer(np.arange(5),np.arange(5))/5)+4*np.cos(4*np.pi*np.subtract.outer(np.arange(5),np.arange(5))/5))/10)
def hess(X,j,om):
 assert abs(X@T-X).max()<1e-12
 M=lap(j)
 B=X[:,:,None]*X[:,None,:]*M+.5*((X**2)@L)[:,:,None]*I
 return (B+T@B@T)*.5-om**2*Q
def neg(H,h,e):
 R=np.zeros((25,25));cnt=0
 for b in H:
  A=b+(2/h**2-e)*I-R/h**4
  cnt+=np.sum(np.linalg.eigvalsh(A)<0)
  R=np.linalg.inv(A)
 return cnt
for label in ['1.0','1.2']:
 d=np.load('sol'+label+'.npz')
 for h in [1,.5,.25]:
  ix=np.arange(int(round(h*20)),len(d['r'])-1,int(round(h*20)))
  X=d['Y'][x][:,ix].T+np.sqrt(2)*np.cos(4*np.pi*z/5)*d['u'][x][:,ix].T
  for j in [0,1,2]:
   H=hess(X,j,d['w'])
   print(label,h,j,*[int(neg(H,h,e)) for e in [-1.e-3,-1.e-4,-1.e-5,0,1.e-5]],flush=True)
