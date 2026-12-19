import numpy as np
rng=np.random.default_rng(402)
def streams(theta,v):
 u=np.stack([np.ones_like(theta),v*np.cos(theta),v*np.sin(theta),np.zeros_like(theta)],1)
 return u[:,:,None]*u[:,None,:]
def features(t):
 return np.stack([t[:,0,0],t[:,1,1]+t[:,2,2],t[:,0,1],t[:,0,2],t[:,1,1]-t[:,2,2],2*t[:,1,2]],1)
def ref(t):
 g=np.diag([-1.,1.,1.,1.])
 tr=np.trace(t@g,axis1=1,axis2=2)
 return 2*np.einsum('aij,bij->ab',t,g@t@g)-np.outer(tr,tr)
train=streams(np.arange(9)*np.pi/4,np.r_[np.ones(8),0.])
def random(n):return streams(rng.uniform(0,2*np.pi,n),rng.random(n))
tests=[streams(rng.uniform(0,2*np.pi,97),1),random(97),np.einsum('ab,abij->aij',rng.dirichlet(np.ones(3),97),random(291).reshape(97,3,4,4))]
for t in [train,train[:8]]:
 for idx in [[0],[0,1],[0,1,2,3],[0,1,4,5],list(range(6))]:
  x=features(t)[:,idx];p=np.linalg.pinv(x); b=p@ref(t)@p.T
  errs=[]
  for a in tests:
   f=features(a)[:,idx];y=ref(a)
   errs.append(np.linalg.norm(f@b@f.T-y)/np.linalg.norm(y))
  print(len(t),idx,np.linalg.matrix_rank(x),*errs)
  if len(idx)==6:
   print(b.round(6))
   if len(t)==9:assert max(errs)<1e-12
