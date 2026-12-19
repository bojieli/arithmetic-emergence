from nearby import *
from bands import make
from itertools import product
v=np.load('winner.npz')
j=int(v['j']);R=rho(j)
x=v['v'][:5]+1j*v['v'][5:];x/=np.linalg.norm(x)
row=(np.einsum('abc,c->ab',R,x)@x.conj()).real
print('j, v',j,x)
print('normalized first disorder',max(abs(np.sort(row)-target)))
# embed into M' = U M Uᵀ with U carrying W coordinate
V,hops=graph(5)
M=(6*np.eye(625)-np.eye(625)[hops].sum(0))/8
K=kernels(M)[1]
x,y,t,w=V.T
min_err=1.
for a,b in product(range(5),repeat=2):
 if a==b==0:continue
 h=K[2]+2*(np.cos(2*np.pi*(w/5+(a*x+b*y)/25))-np.cos(2*np.pi*w/5))
 e=max(abs(np.sort(h)-np.sort(K[2])))/16
 if e<min_err:min_err=e;params=(a,b)
print('nontrivial W lifts, min normalized second gap',min_err,params)
from scipy.optimize import minimize
u=np.arange(5)
# native group X,Y,Z arranged as operator S^y D^x times phase ζ^z
L=np.eye(5,dtype=complex)[(u[None,:]-y[:,None])%5]*z**(2*(t[:,None,None]+x[:,None,None]*u[None,None,:]))
goal=np.sort(K[2])
def obj(f,l):
 q=f[:5]+1j*f[5:]
 g=np.linalg.norm(q);q=q/g
 p=np.einsum('abc,c->ab',L,q)
 m=(p@q.conj()).real
 a=10*m+base
 order=np.argsort(a);d=a[order]-goal
 maxerr=max(abs(d));n=d/maxerr;b=n**(l-1);c=(n@b)**(1/l)
 r=np.empty_like(n);r[order]=b*c**(1-l)
 h=10*r@(p+np.einsum('acb,c->ab',L.conj(),q)-2*m[:,None]*q)/g
 return c*maxerr,np.r_[h.real,h.imag]
eigen,G=np.linalg.eigh(np.einsum('a,abc->bc',K[2],L)/len(K[2]))
print('native eigenvalues',eigen)
start=np.r_[G[:,-1].real,G[:,-1].imag]
best=1.
for a,b in [(1,0),(2,0),(1,1),(2,2),(1,2)]:
 base=2*(np.cos(2*np.pi*x/5)+np.cos(2*np.pi*y/5)+np.cos(2*np.pi*(w/5+(a*x+b*y)/25)))
 for seed in range(4):
  v=start+np.random.default_rng(seed).normal(size=10)*seed*.005
  for l in (2,4,10,20,50,100):
   d=minimize(obj,v,args=(l,),jac=True,method='L-BFGS-B',options={'maxiter':100})
   v=d.x
  if d.fun/16<best:
   best=d.fun/16
   np.savez('secondfit.npz',a=a,b=b,v=v)
   print('new second',a,b,seed,best)
q=np.load('secondfit.npz')
a=int(q['a']);b=int(q['b']);v=q['v']
s=v[:5]+1j*v[5:];s=s/np.linalg.norm(s)
h=10*np.einsum('abc,c->ab',L,s)@s.conj()
newrow=h.real+2*(np.cos(2*np.pi*x/5)+np.cos(2*np.pi*y/5)+np.cos(2*np.pi*(w/5+(a*x+b*y)/25)))
print('normalized second gap, a,b,v',max(abs(np.sort(newrow)-goal))/16,a,b,s)
