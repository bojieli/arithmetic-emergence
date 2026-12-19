from pathlib import Path
import numpy as np
from scipy.sparse.linalg import LinearOperator,cg
from scipy.fft import rfft,irfft

def test(f):
 with open(f,'rb') as src:
  L=int(np.fromfile(src,'i',1)[0]); ids=np.fromfile(src,'i',625).reshape(125,5)
  np.fromfile(src,'d',250)
  b=np.fromfile(src,'d').reshape(L,125)
 N=b.size
 M=(4*np.eye(125)-np.eye(125)[ids[:,1:]].sum(1))/8
 assert np.array_equal(M,M.T) and np.linalg.matrix_rank(M)==124
 def G(x):return (4*x-sum(x[:,i] for i in ids[:,1:].T))/8
 def D(x):return np.roll(x,-1,0)-x
 def T(x):return np.roll(x,1,0)-x
 def harmonic(x):return 1/np.mean(1/x,axis=0)
 A=harmonic(b).mean();B=harmonic(b.mean(1))
 print(f,L,'c0,cinf,alpha cap',np.sqrt(A),np.sqrt(B),(np.sqrt(B)-np.sqrt(A))/(np.sqrt(B)+np.sqrt(A)))
 w,U=np.linalg.eigh(M)
 l=4*np.sin(np.pi*np.arange(1+L//2)/L)**2
 l[0]=np.inf
 def evaluate(h):
  def mat(z):
   x=z.reshape(b.shape)
   return (T(b*D(x))+h*h*G(x)).ravel()
  den=l[:,None]+h*h*w[None,:]
  def pre(z):
   x=rfft(z.reshape(b.shape),axis=0)
   return irfft(((x@U)/den)@U.T,n=L,axis=0).ravel()
  op=lambda fn:LinearOperator((N,N),matvec=fn,dtype=float)
  y=-T(b).ravel()
  z,err=cg(op(mat),y,M=op(pre),rtol=1.e-10,maxiter=200)
  assert not err
  x=z.reshape(b.shape);x-=x.mean(0)
  p=h*h*np.mean(x*G(x));K=np.mean(b*(1+D(x))**2)+p
  bound=(K-A)*(B-K)/(K*(B-A))
  assert A<=K+1e-11 and K<=B+1e-11 and p/K<=bound+1e-9
  print('h',h,'v alpha adaptiveBound residual',np.sqrt(K),p/K,bound,np.linalg.norm(mat(x)-y)/np.linalg.norm(y),flush=True)
 for h in [.002,.01,.02,.04,.08,.16,.32,.64,1.28,2.56,5.12,10.24,20.48]:evaluate(h)
for f in ['../../round741/boost/0_2.bin','../../round770/distances/0_2.bin','../../round771/distances/0_2.bin']:test(f)
