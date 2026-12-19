from model import *
from scipy.special import ellipj,ellipk
from itertools import permutations
mask=np.zeros((N,625))
mask[:,0]=1;mask[:,1]=1
rng=np.random.default_rng(5382)
for _ in range(8):
    x=mask*rng.normal(size=625)
    assert np.max(abs(force(x.ravel(),x.ravel()[D])+.375*x.ravel()**3))<1e-12
A=1.
W=A*np.sqrt(.375);T=4*ellipk(.5)/W
def field(t):
    u=W*(t+np.array([0,T/4]))
    sn,cn,dn,_=ellipj(u,.5)
    x=np.zeros_like(mask)
    x[:,:2]=A*cn
    v=np.zeros_like(x);v[:,:2]=-W*A*sn*dn
    return x.ravel(),v.ravel()
def state(t):
    x,v=field(t)
    return np.r_[x,v]
for n in [5,7]:
    phases=np.arange(n)/n
    y=np.stack([state(t*T) for t in phases])
    assert np.min(np.linalg.norm(np.diff(y,axis=0),axis=1))>1
    obs=0
    for stride in range(1,n):
        err=max(np.max(abs(state(i*T*stride/n)-y[(i*stride)%n])) for i in range(n))
        obs=max(obs,err)
    cnt=0
    for order in permutations(range(n)):
        dates=(order[0]+np.r_[0,np.cumsum(np.diff(order)%n)])
        assert np.all(np.diff(dates)>0) and np.array_equal(dates%n,order)
        cnt+=1
    print('frames',n,'period',T,'distinct monotone embeddings',cnt,'fixed stride permutations starting at 0',n-1,'max phase-space repetition error',obs)
# Exact finite-step discrete recurrence cn analogue at four phases
dt=.0125;A=np.sqrt(2/.375)/dt
X=[]
for a,b in [(A,0),(0,A),(-A,0),(0,-A)]:
    y=np.zeros_like(mask);y[:,:2]=[a,b];X.append(y.ravel())
print('exact position-Verlet four-cycle relative residual',max(np.max(abs(step(X[j-1],x,x[D],dt)-X[(j+1)%4])) for j,x in enumerate(X))/A)
