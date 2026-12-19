from check_exact import *
from scipy.linalg import eigh,solve_banded,eigh_tridiagonal
def test(sol,R,h):
 r=np.arange(h,R,h)
 n=len(r)
 f=evaluate(sol,r)
 X=f[:2]/np.sqrt(2)
 A=X*r
 rho=1-f[2]
 w=freq(sol)
 B0=B/h**2
 O=np.full(n-1,-B0)
 H0=np.zeros((3,n))
 H0[0,1:]=H0[2,:-1]=O
 H0[1]=2*B0+m2@X**2
 # Eliminated exterior constant y=r δρ has zero derivative.
 H0[1,-1]-=B0
 data=dict(R=R,h=h)
 S=np.zeros((2*n,2*n))
 for i in [0,1]:
  U=2*B0+m2[i]*rho**2-w[i]**2
  vals=eigh_tridiagonal(U,O,eigvals_only=True,select='i',select_range=[0,1])
  data['phase'+str(i)]=vals[0]
  data['gap'+str(i)]=vals[1]
  S[i*n:(i+1)*n,i*n:(i+1)*n]=np.diag(U)+np.diag(O,1)+np.diag(O,-1)
 C=np.concatenate([np.diag(2*m2[i]*rho*X[i]) for i in [0,1]])
 S-=C@solve_banded((1,1),H0,C.T)
 val=eigh(S,subset_by_index=[0,1],eigvals_only=True)
 data['fixed_frequency']=val[0]
 data['second']=val[1]
 for i in [0,1]:
  S[i*n:(i+1)*n,i*n:(i+1)*n]+=4*w[i]**2*np.outer(A[i],A[i])/(A[i]@A[i])
 val=eigh(S,subset_by_index=[0,1],eigvals_only=True)
 data['fixed_charge']=val[0]
 data['next']=val[1]
 return data
if __name__=='__main__':
 sol=equilibrium()
 save('stability',[test(sol,R,h) for R,h in [(96,.5),(144,1),(144,.5),(144,.25),(208,.25),(144,.125)]])
