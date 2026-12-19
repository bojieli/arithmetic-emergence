import numpy as np
from itertools import product
for nw in (1,5):
 V=np.array(list(product(range(5),range(5),range(5),range(nw))))
 N=len(V);I=np.eye(N)
 def code(v):return v%[5,5,5,nw]@[25*nw,5*nw,nw,1]
 def step(a,b,c,d):return I[code(V+[a,b,c,d]+V[:,0,None]*[0,0,b,0])]
 x,y,w=step(1,0,0,0),step(0,1,0,0),step(0,0,0,1)
 D=lambda X:2*I-X-X.T
 M=(D(x)+D(y)+D(w))/8
 P=sum(step(0,0,c,0) for c in range(5))/5
 U=I[code(V*[2,2,1,1])]
 Q=I-P+P@U
 C=M+P@(D(x@x)+D(y@y)-D(x)-D(y))/8
 assert np.allclose(C@Q,Q@M)
 X,Y,Z,W=V.T
 perms=[code(V+[a,b,c,d]+V[:,1,None]*[0,0,a,0]) for a,b,c,d in np.eye(4,dtype=int)]
 for a,b,c in product((-1,1),repeat=3):
  perms.append(code(np.stack((a*X,b*Y,a*b*Z,c*W),axis=1)))
  perms.append(code(np.stack((a*Y,b*X,a*b*(X*Y-Z),c*W),axis=1)))
 # neutral Fourier projections
 def H(a,b):
  f=np.exp(2j*np.pi*(a*X+b*Y)/5)
  return np.real(np.outer(f,f.conj()))*(W[:,None]==W)/125
 r=(5-np.sqrt(5))/16;s=(5+np.sqrt(5))/16
 zero=np.zeros_like(M)
 def orb(a,b):return sum(H(c,d) for c,d in set((i*j,k*l) for i,k in [(a,b),(b,a)] for j,l in product((-1,1),repeat=2)))
 projs=np.array([orb(1,0),orb(1,1),orb(2,0),orb(2,2)])
 eig=np.array([r,2*r,s,2*s])
 print('N',N)
 base=None
 for name,F in [('native',M),('dilation',C),('diagonal',M+(2*s-2*r)*(projs[1]-projs[3])),('axis',M+(s-r)*(projs[0]-projs[2]))]:
  assert max(abs(F-F[g[:,None],g]).max() for g in perms)<1.e-13
  L=np.rint(200*F).astype(np.int64)
  assert np.allclose(F,L/200)
  print(name,'coefficients x200',np.unique(L[0],return_counts=True))
  print('sum of cubes x200³',sum(L[0]**3))
  ev,A=np.linalg.eigh(F)
  e,i,n=np.unique(ev.round(10),return_index=True,return_counts=True)
  k=np.stack([N*A[0,j:j+m]@A[:,j:j+m].T for j,m in zip(i,n)])
  T=np.einsum('ix,jx,kx->ijk',k,k,k,optimize=True)/N
  hit=np.where(T[1,1]>1.e-8)[0]
  print('1×1→',[(round(float(e[j]),7),round(float(T[1,1,j]),7)) for j in hit])
  if base is None:base=(e,k,T)
  assert np.array_equal(e,base[0])
  print('first differing projector',np.flatnonzero(np.max(abs(k-base[1]),axis=1)>1.e-8)[:1])
  if nw==1:
   print('neutral shell lightest overlap',projs[:,0,:]@k[1]**2)
 # swap highest two levels in ±1 sector
 Z1=sum(2*np.cos(2*np.pi*c/5)*step(0,0,c,0) for c in range(5))/5
 val,J=np.linalg.eigh(M-D(w)/8)
 bands=[]
 for l in np.unique(val.round(10)):
  G=J[:,abs(val-l)<1.e-8];p=Z1@(G@G.T)
  if np.trace(p)>.1:bands.append((np.mean(val[abs(val-l)<1.e-8]),p))
 (a,p),(b,q)=bands[-2:]
 print('charged control',a,b,np.trace(p),np.trace(q))
 R=M+(b-a)*(p-q)
 assert max(abs(R-R[g[:,None],g]).max() for g in perms)<1.e-13
 ev,A=np.linalg.eigh(R)
 # group double precision levels to 8 decimal places
 e,i,n=np.unique(ev.round(8),return_index=True,return_counts=True)
 k=np.stack([N*A[0,j:j+m]@A[:,j:j+m].T for j,m in zip(i,n)])
 T=np.einsum('ix,jx,kx->ijk',k,k,k,optimize=True)/N
 print('charged row-cube difference',sum(R[0]**3)-sum(M[0]**3))
 print('1x1 max delta',max(abs(T[1,1]-base[2][1,1])))
 print('1x2 mixed changes')
 for h in np.flatnonzero(abs(T[1,2]-base[2][1,2])>1.e-7):print(e[h],T[1,2,h],base[2][1,2,h])
 # exact lightest projector column, nonlinear force and time derivatives
 u=base[1][1]/np.sqrt(10)
 f=1+u
 def deriv(K):
  g=f*(K@(f*f))/2
  return -g,g*(K@(f*f))/2+f*(K@(f*g))
 d=deriv(M);r=deriv(R)
 print('lightest seed initial acceleration, snap deltas',*[np.linalg.norm(v-h)/np.sqrt(N) for v,h in zip(d,r)])
 assert abs(ev-np.linalg.eigvalsh(M)).max()<1.e-12
 assert R[0,1:].max()>1.e-8
 print("largest positive off-diagonal",R[0,1:].max())
 for h in [1,.5,.25,.125,.0625]:
  f=1+h*u
  rms=lambda t:np.linalg.norm(t)/np.sqrt(N)
  print('amp, neutral delta accel /h², charged delta snap/h³',h,rms(deriv(M)[0]-deriv(C)[0])/h**2,rms(deriv(M)[1]-deriv(R)[1])/h**3)
 if nw==1:
  from itertools import permutations
  perms_changed=0
  for perm in permutations(range(4)):
   g=np.array(perm)
   F=M+np.einsum('i,ijk->jk',eig[g]-eig,projs)
   if np.any(g!=np.arange(4)):
    assert np.min(F[0,1:])<0 and np.max(F[0,1:])>1.e-8
    perms_changed+=1
  print('nontrivial point-group neutral permutations signed',perms_changed)
