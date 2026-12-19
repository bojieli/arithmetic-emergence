import numpy as np, sys
sys.path.insert(0,'../../round600/abelian')
from bands import graph, make, kernels
def rows(n):
 nw=n//125
 v,_=graph(nw)
 x,y,t,w=v.T
 m,c=make(nw)
 k=1 if n==125 else 2
 r=np.array([10,16])[:k,None]
 def row(a):return kernels(a)[1][1:k+1]/r
 B=row(m)
 ab=row(c)
 assert np.allclose(B[:,0],1)
 return B,ab
if __name__=='__main__':
 for n in [125,625]:
  for b in rows(n)[0]:
   v,c=np.unique(b.round(10),return_counts=True)
   print(n,len(v),np.diff(v).min(),np.unique(c,return_counts=True),np.diff(v)[np.diff(v)<.001])
def library(n):
 nw=n//125
 v,_=graph(nw);x,y,t,w=v.T
 B,A=rows(n)
 z=np.exp(2j*np.pi/5)
 def carry(j,axis):
  h=B.copy().astype(complex)
  if axis=='w':
   h[1]+=2*(np.cos(2*np.pi*(w/5+j*x/25))-np.cos(2*np.pi*w/5))/16
  else:
   p=B.reshape(len(B),5,5,5,nw)
   f=np.fft.fft(p,axis=3)
   h=np.fft.ifft(f*np.exp(2j*np.pi*j*np.arange(5)[:,None,None,None]*np.array([0,1,2,-2,-1])[None,None,:,None]/25),axis=3).reshape(len(B),n)
  assert abs(h.imag).max()<1.e-10
  return h.real
 def read(file):
  s=np.load('../../round627/robust/'+file+'.npz')
  q=s['v'][:5]+1j*s['v'][5:]
  return s,q/np.linalg.norm(q)
 u=np.arange(5)
 def rho(j):
  return np.eye(5,dtype=complex)[(u[None,:]-x[:,None])%5]*z**(t[:,None,None]+y[:,None,None]*u[None,None,:])*np.exp(2j*np.pi*j*x[:,None,None]/25)
 def coef(R,q):return (np.einsum('abc,c->ab',R,q)@q.conj()).real
 R=rho(0)
 eigenval,Q=np.linalg.eigh(np.einsum('a,abc->bc',B[0]*10,R)/n)
 v=Q[:,-1];d=np.eye(5)[:,0]-v*v[0].conj();d/=np.linalg.norm(d)
 assert np.max(abs(coef(R,v)-B[0]))<1e-10
 rot=B.copy();rot[0]=coef(R,v*np.cos(.03)+d*np.sin(.03))
 opt=B.copy()
 if n==125:
  s,q=read('winner');opt[0]=coef(rho(int(s['j'])),q)
 else:
  s,q=read('secondfit')
  L=np.eye(5,dtype=complex)[(u[None,:]-y[:,None])%5]*z**(2*(t[:,None,None]+x[:,None,None]*u[None,None,:]))
  opt[1]=(10*coef(L,q)+2*(np.cos(2*np.pi*x/5)+np.cos(2*np.pi*y/5)+np.cos(2*np.pi*(w/5+(int(s['a'])*x+int(s['b'])*y)/25))))/16
 bank=dict(native=B,abelian=A,zlift=carry(1,'z'),optimized=opt)
 if n==625:bank.update(wlift=carry(1,'w'))
 extra=dict(unseen=carry(2,'z' if n==125 else 'w'),rotated=rot)
 for b in [*bank.values(),*extra.values()]:
  assert np.allclose(b[:,0],1) and np.allclose(b.mean(1),0) and np.allclose(np.mean(b*b,1),1/np.array([10,16][:len(b)]))
 return bank,extra
