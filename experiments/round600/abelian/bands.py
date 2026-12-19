import numpy as np
from itertools import product

def spectrum(root):
 d=root(5)
 r,s=(5-d)/16,(5+d)/16
 def charged(a):
  return [(5+a)/16]+[(15-a+i*root(70+2*a))/32 for i in (-1,1)]+[(5+i*root((5+a)/2))/8 for i in (-1,1)]
 return [0,r,s,2*r,2*s,r+s],charged(d),charged(-d)
def graph(nw):
 V=np.array(list(product(range(5),range(5),range(5),range(nw))))
 def code(v):return v%[5,5,5,nw]@[25*nw,5*nw,nw,1]
 def step(a,b,c,d):return code(V+[a,b,c,d]+V[:,0,None]*[0,0,b,0])
 g=np.stack([step(a,b,0,c) for a,b,c in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]])
 return V,g
def make(nw):
 V,g=graph(nw);N=len(V)
 M=(6*np.eye(N)-np.eye(N)[g].sum(0))/8
 neutral,h1,h2=spectrum(np.sqrt)
 freq=np.array([0,*neutral[1:3],*neutral[1:3][::-1]])
 def eig(a,b,c,d):
  if not c:return freq[a]+freq[b]+freq[d]
  band=h1 if c in (1,4) else h2
  return sorted(band)[a*pow(int(c),-1,5)%5]+freq[d]
 E=np.array([eig(*v) for v in V])
 F=np.exp(2j*np.pi*(V@V.T)/5)
 C=(F*E)@F.conj().T/N
 assert abs(C.imag).max()<1.e-12
 C=C.real
 assert abs(C.reshape(5,5,5,nw,N).sum(2)-M.reshape(5,5,5,nw,N).sum(2)).max()<1e-12
 assert abs(np.sort(E)-np.linalg.eigvalsh(M)).max()<1.e-12
 return M,C
def kernels(M):
 ev,U=np.linalg.eigh(M)
 e,i,n=np.unique(ev.round(10),return_index=True,return_counts=True)
 K=np.stack([len(M)*U[0,j:j+m]@U[:,j:j+m].T for j,m in zip(i,n)])
 return np.array([np.mean(ev[j:j+m]) for j,m in zip(i,n)]),K
if __name__=='__main__':
 for nw in (1,5):
  M,C=make(nw)
  print('N, max mismatch, max comparator off-diagonal',len(M),abs(np.linalg.eigvalsh(M)-np.linalg.eigvalsh(C)).max(),C[0,1:].max())
  for label,A in [('native',M),('abelian',C)]:
   e,K=kernels(A)
   T=np.einsum('ix,jx,kx->ijk',K,K,K,optimize=True)/len(A)
   print(label,'first pair distribution',[(round(float(e[j]),7),round(float(T[1,1,j]),7)) for j in np.flatnonzero(T[1,1]>1.e-7)])
   print('max T distance to integer',abs(T-T.round()).max())
   u=K[1]/np.sqrt(10)
   def force(f):return f*(A@(f*f))/2
   h=.125
   z=force(1+h*u)+force(1-h*u)
   print('one column projected T112',10*K[2]@z/len(A)/h**2/(2*e[1]+e[2]))
