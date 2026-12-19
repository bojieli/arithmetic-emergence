from equilibrium import *
def calculate(label,q,N,L=600):
 d=np.load(f'{label}_uniform_{N}_500.npz');X=d['A'][:L,:,:1];r=d['r'][:L];w=float(d['w']);h=.5
 sq=(1-np.cos(2*np.pi*q/5))/4
 background=lambda j:float(M(j)[0,0]) if j%5 else 0.
 pert=lambda j:background(j) if j%5 else sq
 a=mixed.unpack(X)
 H=np.zeros((L,2*N+1,2*N+1))
 for i in range(N+1):
  for j in a:
   z=sum((background(i-j)/2+pert(j+t))*a[t]*a[i-j-t] for t in a if i-j-t in a)[:,0]
   for k,y in ([(0,1)] if not j else [(2*abs(j)-1,1),(2*abs(j),1j*np.sign(j))]):
    H[:,max(0,2*i-1),k]+=(z*y).real
    if i:H[:,2*i,k]+=(z*y).imag
 mixed.n=1;mixed.weights=np.ones(1)
 mixed.M=lambda j:np.array([[pert(j)]])
 G=lap(r,w,h,N,X[-1,0,:].mean())
 idx=2+10*(2*N+1)
 J=G+sp.bsr_matrix((H,np.arange(L),np.arange(L+1)),shape=G.shape)+sp.coo_matrix(([1.],([idx],[idx])),shape=G.shape)
 J=J.tolil()
 J[0,0]=J[0,0]
 J[-(2*N+1),-(2*N+1)]+= (1-np.exp(-2*np.arcsinh(.5*h*np.sqrt(sq))))/h**2
 U=X.copy();U[:,0]-=1;U*=r[:,None,None]
 F=np.array([0]+[j for j in range(1,N+1) for _ in range(2)])[None,:,None]
 W=np.array([1]+[2]*(2*N))[None,:,None]
 dw=sp.linalg.spsolve(J.tocsc(),(2*w*F**2*U).ravel(),permc_spec='NATURAL').reshape(U.shape)
 Q=w*h*np.sum(W*F**2*U**2)
 Qp=h*np.sum(W*F**2*U*(U+2*w*dw))
 rate=2*Q/Qp
 Tnorm=.5*np.sum((W*(F*w)**2*(1+(F*w)**2/.16)*U**2)[:200])*h
 print(label,q,N,'Q Qprime rate amp phase',Q,Qp,rate,abs(rate/w)*np.sqrt(Tnorm),rate/w*Tnorm)
for label in ['mixed','weak']:
 for q in [1,2]:
  for N in [3,4,5]:
   if N==3:continue
   calculate(label,q,N)
