from calc import *
from scipy.optimize import linprog
from functools import lru_cache
from math import comb, factorial
n=12
z=(1-np.cos(np.arange(n+1)*np.pi/n))/2
B=np.array([[comb(n,i)*s**i*(1-s)**(n-i) for i in range(n+1)] for s in z])
inv=np.linalg.inv(B)
c=math.sqrt(alpha*(1+K0))
mu=alpha*K0
def nodes(K,h):
 return ((np.arange(round(K/h))[:,None]+z)*h).ravel()
def coef(f):return f.reshape(-1,n+1)@inv.T
def rem(h,L,R):return R*(L*h)**(n+1)/factorial(n+1)*2**(1-2*n)
@lru_cache(None)
def spec(tag,j):
 v,p=eig(tag,np.array([0]),np.array([0]),1,1)
 return mu*v.reshape(5,5,5)[:,j].ravel(),5*p.reshape(5,5,5)[:,j].ravel()
def values(tag,k,t):
 out=[]
 for j in (1,2):
  l,p=spec(tag,j)
  omega=np.sqrt((c*k[:,None])**2+l).ravel()
  out.append(np.cos(np.outer(t,omega)).reshape(len(t),len(k),len(p))@p)
 return np.stack(out)
def mat(pair,k,t):
 tag,sw=pair.split('/')
 return (values(r['ref'],k,t)-values(tag,k,t)[::(-1 if sw=='1' else 1)]).reshape(-1,len(k))
def lp(A):
 n,m=A.shape
 B=A/np.max(abs(A));C=np.r_[B,-B]
 for tol in [1.e-9,1.e-8,1.e-7]:
  l=linprog(np.r_[np.zeros(m),1.],A_ub=np.c_[C,-np.ones(len(C))],b_ub=np.zeros(len(C)),A_eq=np.r_[np.ones(m),0][None,:],b_eq=[1.],method='highs',options={'primal_feasibility_tolerance':tol,'dual_feasibility_tolerance':tol,'time_limit':4.})
  if l.success:break
 if not l.success:raise ValueError(l.message)
 p=np.maximum(0,l.x[:-1]);p/=p.sum()
 w=-l.ineqlin.marginals
 w=w[:n]-w[n:]
 return p,w/max(1,np.sum(abs(w)))
def sparse(x):return {int(i):float(v) for i,v in enumerate(x) if v!=0}
def dual(A,K):
 t=np.arange(1,129)/4
 k=nodes(K,.05)
 C=A.reshape(256,-1,n+1)@inv.T
 C=C.reshape(256,-1)
 ids=list(range(0,len(k),13))+[len(k)-1]
 best=-100.
 for i in range(16):
  p,w=lp(C[:,ids])
  g=w@C
  if np.min(g)>best:best=float(np.min(g));sol=sparse(w)
  if np.min(g)>np.max(abs(C[:,ids]@p))-max(2.e-10,0.001*best):break
  sel=np.argsort(g)[:16]
  ids=sorted(set(ids).union(sel))
 return dict(lower=best-rem(.05,c*32,2+8*mu*32**2),w=sol,it=i)
def upper(pair,K,step=40):
 k=np.arange(round(K*step)+1)/step
 t=np.arange(1,257)/8
 A=mat(pair,k,t)
 p,w=lp(A)
 q=p**2;q[0]*=2
 tt=nodes(32,.125)
 ix=p>0
 gap=mat(pair,k[ix],tt)@p[ix]
 v=coef(gap)
 return dict(upper=float(np.max(abs(v)))+rem(.125,math.sqrt((c*K)**2+8*mu),2),grid=float(np.max(abs(A@p))),p=sparse(p),step=step,peak=float(k[ix].max()),curvature=float(p@k**2),gradient=float((q@k**2)/q.sum()))
if __name__=='__main__':
 k=nodes(2,.05);t=np.arange(1,129)/4
 R=values(r['ref'],k,t)
 D={K:{} for K in (.5,1.,2.)}
 for j,tag in enumerate(tags):
  if tag==r['ref']:continue
  M=values(tag,k,t)
  for sw in (0,1):
   A=(R-M[::(-1 if sw else 1)]).reshape(-1,len(k))
   for K in D:D[K][tag+'/'+str(sw)]=dual(A[:,:round(K/.05)*13],K)
  if j%5==0:print(j,tag,flush=True)
 for K,G in D.items():
  for pair in sorted(G,key=lambda key:G[key]['lower'])[:4]:
   z0=upper(pair,K)
   G[pair].update(z0)
   print(K,pair,G[pair]['lower'],z0['upper'],z0['gradient'],flush=True)
 Path('bounds.json').write_text(json.dumps(D))
