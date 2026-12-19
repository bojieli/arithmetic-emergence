import numpy as np
from scipy.integrate import solve_ivp
from math import prod
shape=(10,5,4,5)
X,Y,W,Z=np.indices(shape)
Id=np.arange(np.prod(shape)).reshape(shape)
def shift(ax,j):
 if ax==0:return np.roll(Id,-j,axis=0)
 if ax==2:return np.roll(Id,-j,axis=2)
 return Id[X,(Y+j)%5,W,(Z+j*X)%5]
w={1-5*j:prod((.2-k)/(j-k) for k in range(-3,4) if j!=k) for j in range(-3,4)}
# sparse matrix of primitive stiffness
from scipy.sparse import csr_matrix
def row(ax,j):
 return csr_matrix((np.ones(Id.size),(Id.ravel(),shift(ax,j).ravel())),shape=(Id.size,Id.size))
M=(6*row(0,0)-sum(v*(row(ax,j)+row(ax,-j)) for ax in range(3) for j,v in w.items()))/8
F=[(row(ax,5)-row(0,0))/5 for ax in range(3)]
G=F+[(g+g.T)*(-5/np.sqrt(300)) for g in F]
GT=[g.T.tocsr() for g in G]
def force(q):
 t=np.tanh(q);l=np.tanh(4*t);v=np.exp(.5*l);c=np.exp(t+.5*t*t)
 force=M@q
 g2=0.
 for g,h in zip(G,GT):
  t1=g@q;g2+=t1*t1
  force+=h@(v*t1)
 force+=v*(1-l*l)*(1-t*t)*g2
 return c,force
def rhs(t,q):
 a,p=q.reshape(2,-1);c,f=force(a)
 return np.r_[c*p,-c*f]
x,b=np.polynomial.legendre.leggauss(10)
def obs(y):
 q,p=y.reshape(2,-1)
 u=np.tanh(q[:,None]*(x+1)*.5)
 Q=(np.exp(-u-.5*u*u)@b)*.5*q
 c,f=force(q)
 def spec(t):return np.fft.fft(t.reshape(-1,5),axis=1)[:,1:3]/5
 a=spec(Q);m=spec(p);h=spec(c*f)
 j=2*(a*m.conj()).imag.mean(0)
 torque=-2*(a*h.conj()).imag.mean(0)
 return np.r_[j[0],j@[1,2],torque[0],torque@[1,2]]
aList=[.08,.04,.02,.01,.005]
for order in [2,1]:
 vals=[]
 for seed in range(10):
  rng=np.random.default_rng(177+seed)
  def pair(r):
   z=rng.normal(size=(2,200,1,2))
   phi=2*np.pi*r*np.arange(5)/5
   return (z[...,0]*np.cos(phi)+z[...,1]*np.sin(phi)).ravel()
  first=pair(1);second=pair(2)
  seedvals=[]
  for a in aList:
   state=a*first+a**order*second
   z=obs(state)
   ans=solve_ivp(rhs,(0,1.5),state,method='DOP853',rtol=3e-12,atol=1.e-15)
   assert ans.success
   end=obs(ans.y[:,-1])
   seedvals.append(np.r_[z[2:],end[:2]-z[:2]])
  vals.append(seedvals)
 vals=np.array(vals)
 np.savetxt('order%d.txt'%order,vals.reshape(-1,4))
 med=np.median(abs(vals),axis=0)
 slopes=np.log2(med[-2]/med[-1])
 per=np.log2(abs(vals[:,-2]/vals[:,-1]))
 print('order',order,'median torque1,combined,change1,combined\n',med,'\nslopes',slopes,'range',per.min(0),per.max(0))
