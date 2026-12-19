import numpy as np
from itertools import product
V=np.array(list(product(range(5),repeat=4)))
N=len(V)
I=np.eye(N)
def shift(a,b,c,d):
 return I[((V+[a,b,c,d]+V[:,0,None]*[0,0,b,0])%5)@[125,25,5,1]]
x,y,w=shift(1,0,0,0),shift(0,1,0,0),shift(0,0,0,1)
M=(6*I-x-x.T-y-y.T-w-w.T)/8
s=np.ones(N);s[0]=-1
Ms=s[:,None]*M*s
E,U=np.linalg.eigh(M)
ev,idx,n=np.unique(E.round(10),return_index=True,return_counts=True)
u=np.add.reduceat(E,idx)/n
def solve(sw):
 order=np.arange(len(n)-1,0,-1)
 order[[sw,sw+1]]=order[[sw+1,sw]]
 m,p=u[order],n[order]/N
 r=p*m/N
 D=p*(1-.75/m)
 W=(m[:,None]-m)**2*np.outer(p/m,p/m)
 # sum_{j<l} log(exp y_l-exp y_j) = sum y_l+log(1-exp(y_j-y_l))
 L=D+np.tril(W,-1).sum(1)
 assert np.all(L.cumsum()>0)
 print('swap',sw,'minimum prefix',min(L.cumsum()))
 y=-np.log(u[:0:-1])
 for it in range(200):
  z=np.exp(y)
  gaps=z[:,None]-z+np.eye(len(z))
  grad=r*z-D-z*(W/gaps).sum(1)
  if abs(grad).max()<2.e-14:break
  A=W*np.outer(z,z)/gaps**2
  d=np.linalg.solve(np.diag(A.sum(1)+r*z)-A,grad)
  alpha=1
  while min(np.diff(y-alpha*d))<=0:alpha*=.5
  y-=alpha*d
 assert it<199
 a=np.ones(len(n))
 a[order]=z*m
 print('steps, residual, avg, min, max, weighted inverse',it,abs(grad).max(),n@a/N,min(a),max(a),n@(1/a)/N)
 for j in range(max(0,sw-1),min(len(order),sw+3)):
  print(j,m[j],a[order[j]],1/z[j])
 return (U*np.repeat(a,n))@U.T
def stats(name,A,B):
 print(name)
 e,Q=np.linalg.eigh(A)
 R=(Q*e**-.5)@Q.T
 v=s/np.sqrt(N);w=np.ones(N)/np.sqrt(N)
 H=R@Ms@R
 f,F=np.linalg.eigh(H)
 weights=(F.T@(R@v))**2
 print('direct uniform,flip; free uniform,flip; pole, gapped weight, product deficit')
 h=v@A@v
 print(w@A@w,h,np.linalg.norm(R@w)**2,weights.sum(),weights[0],weights[1:].sum(),h*weights.sum()-1)
 print('site direct, free, discrepancy integral at z=-1')
 print(A[0,0],(R@R)[0,0],sum(weights[1:]*f[1:]/(1+f[1:])))
 print('k², uniform/flip lowest phase speed squared, max sorted squared frequency difference')
 for t in (0,.01,.03,.5,2.):
  L=np.linalg.eigvalsh(R@(M+t*B)@R)
  J=np.linalg.eigvalsh(R@(Ms+t*B)@R)
  print(t,L[0]/(t or 1),J[0]/(t or 1),max(abs(L-J)))
 print('double flip t=0 difference')
 ss=s.copy();ss[1]=-1
 print(max(abs(np.linalg.eigvalsh(R@M@R)-np.linalg.eigvalsh(R@(M*ss[:,None]*ss)@R))))
 # beta in generalized pencil
 G=R@B@R
 alpha=F[:,0]@G@F[:,0]
 beta=sum((F[:,1:].T@(G@F[:,0]))**2/f[1:])
 print('alpha beta',alpha,beta)
 assert abs(h*weights[0]-1)<1.e-10
A=solve(0)
stats('swap top',A,A)
A=solve(14)
stats('swap middle',A,A)
T=.2*(w+w.T-w@w-w.T@w.T)
A=I+T
stats('direct blind',A,A)
A=np.linalg.inv(I+T)
stats('inverse blind',A,A)
stats('inverse blind scalar B',A,I)
stats('scalar A split B',I,I+T)
A=solve(0)
R=np.linalg.inv(np.linalg.cholesky(A))
one=np.ones(N)
ss=s.copy();ss[1]=-1
def prod_ratio(v):
 e=np.linalg.eigvalsh(R@(M*v*v[:,None])@R.T)
 return np.sum(np.log(e[1:]))
p0=prod_ratio(one);p1=prod_ratio(s);p2=prod_ratio(ss)
print('pdet ratio, direct ratio for single and double flips')
for p,v in [(p1,s),(p2,ss)]:
 print(np.exp(p-p0),v@A@v/(one@A@one))
print('A01 actual and reconstructed',A[0,1],N/8*(np.expm1(p2-p0)-2*np.expm1(p1-p0)))
# local impulse test in sign channel for normalized projected velocity
for a in [A,I+T,I]:
 r=np.linalg.inv(np.linalg.cholesky(a));v=s/np.sqrt(N)
 f,F=np.linalg.eigh(r@Ms@r.T)
 W=(F.T@(r@v))**2
 print('fractional velocity loss at time one, initial curvature, two normalized imaginary-axis responses')
 print(np.dot(W[1:],1-np.cos(np.sqrt(f[1:])))/W.sum(),W@f,(W/(1+f)).sum(),(W/(1+f/4)).sum())
# single t counterexample with A and B both functions of M
A=I+.05*M
D=np.linalg.inv(A)
a=D.sum(0).mean()
L=M@((2*D[0,0]-a)*I-D)
J=np.ones_like(I)/N
P=-L+2*L[0,0]*I
P=P-N/(N-2)*P.sum(0).mean()*J
B=(2*I-P)@A
assert np.linalg.norm(P@s-Ms@D@s)<1.e-11
assert np.linalg.norm(B-B.T)<1.e-11
print('single-t control, min and max speed squared',np.linalg.eigvalsh(B@D)[[0,-1]])
v=s/np.sqrt(N)
for t in (0,.5,1,2):
 H=Ms+t*B
 u=D@v; y=H@u
 variance=(y@D@y/(v@u))-(u@y/(v@u))**2
 print('t, frequency mean, variance',t,u@y/(v@u),variance)
