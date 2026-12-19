import numpy as np
from itertools import product
V=np.array(list(product(range(5),repeat=4)))
N=len(V)
I=np.eye(N,dtype=np.int64)
def code(V):return V%5@[125,25,5,1]
def step(a,b,c,d):
 return I[code(V+[a,b,c,d]+V[:,0,None]*[0,0,b,0])]
x,y,w=step(1,0,0,0),step(0,1,0,0),step(0,0,0,1)
L=6*I-x-x.T-y-y.T-w-w.T
P=sum(step(0,0,c,0) for c in range(5))
U=I[code(V*[1,1,1,2])]
Q=P+(5*I-P)@U
C=5*L+(5*I-P)@(w+w.T-w@w-w.T@w.T)
assert np.array_equal(Q@Q.T,25*I)
assert np.array_equal(C@Q,5*Q@L)
assert np.array_equal(Q.sum(1),np.full(N,5))
X,Y,Z,W=V.T
perms=[code(V+[a,b,c,d]+V[:,1,None]*[0,0,a,0]) for a,b,c,d in np.eye(4,dtype=int)]
for a,b,c in product((-1,1),repeat=3):
 perms.append(code(np.stack((a*X,b*Y,a*b*Z,c*W),axis=1)))
 perms.append(code(np.stack((a*Y,b*X,a*b*(X*Y-Z),c*W),axis=1)))
for p in perms:
 assert (C==C[p[:,None],p]).all()
print('integer conjugacy and symmetry checks passed')
print('adjacency fourth moment at root',((L[0]-6*I[0])@(L-6*I))@((L-6*I)@(L[0]-6*I[0])))
bands=[]
for K in (5*L,C):
 print('coefficients x40 and multiplicity',np.unique(K[0],return_counts=True))
 print('row cube x64000',sum(K[0]**3))
 X0=np.ones(N,dtype=np.int64)+I[0]
 g=X0*(K@(X0**2))
 def J(v):return v*(K@(X0**2))+2*X0*(K@(X0*v))
 B=4*g*(K@(X0*g))+2*X0*(K@(g*g))
 print('integer derivatives order 2,4,6 scaled by 80,80²,80³',-g[0],J(g)[0],(-3*B-J(J(g)))[0])
 eig,F=np.linalg.eigh(K/40)
 ev,idx,n=np.unique(eig.round(10),return_index=True,return_counts=True)
 ker=np.stack([N*F[0,i:i+j]@F[:,i:i+j].T for i,j in zip(idx,n)])
 bands.append((ev,ker,np.einsum('ir,jr,kr->ijk',ker,ker,ker,optimize=True)/N))
print('max spectrum and site-weight discrepancies',abs(bands[0][0]-bands[1][0]).max(),abs(bands[0][1][:,0]-bands[1][1][:,0]).max())
a,b=[v[2] for v in bands]
for j in (1,2):
 print('band pair 1',j,'target rank, eigenvalue, sum squares native, comparator')
 for h in np.flatnonzero(abs(a[1,j]-b[1,j])>1.e-8):
  print(n[h],ev[h],a[1,j,h],b[1,j,h])
def evolve(K,dt):
 # force acts by row translated sparse kernel
 ix=np.nonzero(K)[1].reshape(N,-1)
 weights=np.take_along_axis(K,ix,axis=1)/80
 def force(X):return -X*np.sum(weights*(X[ix]**2),axis=1)
 u=np.ones(N)+I[0];v=np.zeros(N)
 f=force(u)
 out=[]
 for t in range(round(1/dt)):
  v+=dt/2*f
  u+=dt*v
  f=force(u)
  v+=dt/2*f
  if (t+1)%(round(.25/dt))==0:out.append(u[0])
 return np.array(out)
for dt in (1/256,1/512,1/1024):
 u=evolve(5*L,dt);v=evolve(C,dt)
 print('dt, diff @.25,.5,.75,1 and normalized 6th derivatives',dt,v-u,(v-u)*720/(np.arange(1,5)/4)**6)
