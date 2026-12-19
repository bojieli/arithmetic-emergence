exec(open('mesh.py').read().split('def solve_mesh')[0])
from scipy.sparse.linalg import eigsh
def H(X,w,bits,t):
 shift=(1-2*((bits>>np.maximum(0,x-1))%2))*x
 V=I[5*x+(z+shift)%5]*np.exp(2j*np.pi/5)
 M=t*((4*I-U-U.T-V-V.conj().T)/8)+(1-t)*(L+I*(2-2*np.cos(2*np.pi/5))/8)
 A=X[:,:,None]*X[:,None,:]*M+.5*((X**2)@L)[:,:,None]*I
 return (A+T@A@T)/2-w*w*Q
for label in ['1.2','1.5','1.7']:
 d=np.load('sol'+label+'.npz');w=float(d['w'])
 for h in [.5,.25]:
  ix=np.arange(round(h*20),round(90/h)*round(h*20),round(h*20));n=len(ix)
  X=d['Y'][x][:,ix].T+np.sqrt(2)*np.cos(4*np.pi*z/5)*d['u'][x][:,ix].T
  A=diags([-1.,2.,-1.],[-1,0,1],shape=(n,n))/h**2
  for bits,t in [(i,1.) for i in range(16)]+[(0,t) for t in [0.,.5,.9,.95,.99]]:
   B=H(X,w,bits,t)
   if bits==0 and t==1: assert abs(B-hess(X,1,w)).max()<1e-12
   K=(kron(A,eye(25))+bd(B)).tocsc()
   e=eigsh(K,k=1,sigma=-.05,tol=1e-8,return_eigenvectors=False)[0]
   print(label,h,bits,t,e,count(B,h,-1.e-6),flush=True)
