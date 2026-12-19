import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.special import ellipk,ellipj
from scipy.integrate import solve_ivp
from itertools import product
def matrix(dim):
 if dim==1:
    a=np.eye(5)
    return coo_matrix((2*a-np.roll(a,1,0)-np.roll(a,-1,0))/8).tocsr()
 ind=np.arange(625).reshape((5,)*4)
 x,y,w,z=np.indices(ind.shape)
 ids=ind.ravel()
 i=np.tile(ids,3)
 j=np.r_[ind[(x+1)%5,y,w,z].ravel(),ind[x,(y+1)%5,w,(z+x)%5].ravel(),ind[x,y,(w+1)%5,z].ravel()]
 D=coo_matrix((np.r_[np.ones(len(i)),-np.ones(len(i))],(np.tile(np.arange(len(i)),2),np.r_[i,j])),shape=(len(i),625)).tocsr()
 return D.T@D/8
def multiplier(c):
 T=4*np.sqrt(2)*ellipk(.5)
 def rhs(t,v):return v[1],c*ellipj(t/np.sqrt(2),.5)[1]**2*v[0]/2
 B=np.stack([solve_ivp(rhs,[0,T],y,rtol=1e-12,atol=1e-14,method='DOP853').y[:,-1] for y in np.eye(2)],axis=1)
 return max(abs(np.linalg.eigvals(B)))
rng=np.random.default_rng(399)
for dim in [1,3]:
 M=matrix(dim)
 n=M.shape[0]
 assert np.allclose(M.diagonal(),dim/4) and np.max(abs(M@np.ones(n)))<1e-14
 if dim==1:sets=[np.flatnonzero(bits) for bits in product((0,1),repeat=5) if 0<sum(bits)<5]
 else:sets=[rng.choice(n,size=size,replace=False) for size in (1,5,30,125,312,500,620,624) for _ in range(8)]
 scale=[]
 for ids in sets:
    b2=np.zeros(n)
    b2[ids]=spsolve(M[ids,:][:,ids],np.ones(len(ids)))
    b=np.sqrt(b2)
    v=M@b2
    assert min(b[ids])>0 and abs(b*v-b).max()<1e-8
    j=np.argmin(v)
    assert b[j]==0 and -v[j]>=len(ids)/(n-len(ids))-1e-8
    scale.append(-v[j])
 print(dim,'cases',len(sets),'c extrema',min(scale),max(scale),'slowest worst-coordinate amplification',multiplier(min(scale)))
for c in [1/624,1/6,.5,1,4]:print(c,multiplier(c))
