import sys,ctypes as ct,numpy as np
sys.path.insert(0,'../../round718/mixing')
from cell import *
from concurrent.futures import ThreadPoolExecutor
solver=ct.CDLL('./solver.dylib').solve
vec=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
solver.argtypes=(ct.c_int,vec,vec,ct.c_double);solver.restype=ct.c_int
mulidx=indices(G)
left=indices(steps.values())
x=np.array(G)[:,0]
small=1.+(x<2)
def law(e):
 P=np.zeros((N,N))
 for i in range(N):
    w=np.array([e if (x[i]<2)!=(x[j]<2) else .25 for j in left[:2,i]])
    P[i,left[:2,i]]=w
    P[i,left[2:,i]]=(1-w.sum())/2
 assert np.allclose(P,P.T) and np.allclose(P.sum(axis=0),1)
 return P
def medium(tag,n,seed):
 rng=np.random.default_rng(seed)
 p=np.zeros((3,n,n,n),dtype=np.int32)
 trans=law(.002 if tag=='gated' else .25)
 probs=np.cumsum(trans[np.arange(N),left],axis=0)
 for a in range(3):
    X=p[a].swapaxes(2,2-a)
    X[:,:,0]=rng.integers(N,size=(n,n))
    for j in range(1,n):
      old=X[:,:,j-1]
      nxt=(rng.random((n,n))>probs[:3,old]).sum(axis=0)
      X[:,:,j]=old if tag=='frozen' and a==0 else left[nxt,old]
 return p
def run(job):
 tag,n,seed,labels=job
 p=medium(tag,n,seed)
 coef=small if tag in ['gated','binary'] else b
 data=[]
 for label in labels:
    stiff=coef[mulidx[p,label]]
    z=np.zeros(11)
    its=solver(n,stiff,z,1e-8)
    assert its>=0 and np.isfinite(z).all() and z[9]<1.1e-8 and z[10]<1e-7
    data.append([tag,n,seed,label,*z,its,*stiff.mean(axis=(1,2,3))])
 return data
if __name__=='__main__':
 # five evenly spaced x values include the comparative translated pair
 subset=[0,25,50,75,100]
 jobs=[]
 for n,R in [(6,24),(10,24),(16,16),(24,8)]:
    for seed in range(1000,1000+R):
        jobs.append(('walk',n,seed,range(N) if n==10 and seed<1002 else subset))
        for tag in ['gated','binary','frozen']:
            jobs.append((tag,n,seed,[0,50] if tag!='frozen' else [0]))
 print('tag n seed label xx xy xz yx yy yz zx zy zz balance flux iterations bx by bz')
 with ThreadPoolExecutor(5) as pool:
    for panel in pool.map(run,jobs):
        for row in panel:print(*row)
        sys.stdout.flush()
