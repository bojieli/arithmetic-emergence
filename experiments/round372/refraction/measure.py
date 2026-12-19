import numpy as np, scipy.sparse as sp
from concurrent.futures import ProcessPoolExecutor
def test(args):
 N,eps,dt,d=args
 x=np.arange(N)-N//2;L=N/(2*np.pi);k=.12;steps=round(.5*L/dt)
 I=sp.eye(N,format='csr')
 def R(j):return sp.csr_matrix((np.ones(N),(np.arange(N),(np.arange(N)+j)%N)),shape=(N,N))
 T=2*I-R(5)-R(-5)
 t=2-2*np.cos(5*k)
 D=[(R(5)-I)/5,T/np.sqrt(300)]
 gz=t/25+t*t/300
 M=0;mz=0
 for j,w in zip([1,4,6,9,11,14,16],[73920,13860,-9240,-2464,2016,264,-231]):
  M=M+w/(78125*8)*(2*I-R(j)-R(-j))
  mz+=w/(78125*8)*(2-2*np.cos(j*k))
 diag=sp.diags
 def op(S):
  if d=='C':
   B=diag(1+S)
   return np.ones(N),B@(M+mz*I)@B+diag(M@(S+.5*S*S))+sum(A.T@A for A in D)+gz*I
  h=np.tanh(S);l=np.tanh(4*(d-1)*h);v=np.exp(l/2)
  b=2*(d-1)*(1-l*l)*(1-h*h)
  bp=-2*h*b-4*l*b*b/(1-l*l)
  H=M+mz*I+diag(v*gz)
  for A in D:
   y=A@S;J=diag(v*b*y)@A
   H=H+A.T@diag(v)@A+J+J.T+diag(.5*v*(bp+b*b)*y*y)
  return np.exp(2*h),H
 def energy(s):
  if d=='C':f=s+s*s/2;v=1
  else:f=s;v=np.exp(.5*np.tanh(4*(d-1)*np.tanh(s)))
  return .5*np.sum(f*(M@f)+v*sum((A@s)**2 for A in D))
 def grad(s):
  if d=='C':return (1+s)*(M@(s+s*s/2))+sum(A.T@(A@s) for A in D)
  h=np.tanh(s);l=np.tanh(4*(d-1)*h);v=np.exp(l/2)
  return M@s+sum(A.T@(v*(A@s))+v*(d-1)*(1-l*l)*(1-h*h)*(A@s)**2 for A in D)
 q0=np.exp(-.5*(4*x/L)**2);c=np.average(np.cos(x/L),weights=q0**2)
 vals=[]
 for sign in [1,-1]:
  S=sign*eps*np.sin(x/L);K,H=op(S)
  q=q0.astype(complex);p=-1j*np.sqrt(gz+mz)*q/K
  p+=.5*dt*(H@q)
  for _ in range(steps):
   p-=dt*(H@q);q+=dt*K*p
  vals.append(np.vdot(q,(np.roll(q,-1)-np.roll(q,1))/2).imag/np.vdot(q,q).real/k)
 r=(vals[1]-vals[0])/(2*eps*dt*steps/L*c)
 S=.08*np.sin(.17*x);K,H=op(S)
 H=H-diag((1+S)**2*mz+gz if d=='C' else mz+gz*np.exp(.5*np.tanh(4*(d-1)*np.tanh(S))))
 u=np.random.default_rng(50).normal(size=N);a=1e-5
 e=abs((energy(S+a*u)+energy(S-a*u)-2*energy(S))/a**2/(u@(H@u))-1)
 g=np.linalg.norm((grad(S+a*u)-grad(S-a*u))/(2*a)-H@u)/np.linalg.norm(H@u)
 return (*args,r,*vals,e,g)
if __name__=='__main__':
 with ProcessPoolExecutor(12) as pool:
  for z in pool.map(test,[(n,e,t,d) for n,e,t in [(2048,.001,.5),(4096,.001,.5),(8192,.001,.5),(4096,.0005,.5),(4096,.001,.25)] for d in [-1,0,1,2,'C']]): print(*z,flush=True)
