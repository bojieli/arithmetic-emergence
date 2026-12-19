from grow import *
from grid import reduced
from itertools import combinations_with_replacement
def table9(mode):
    R=np.random.default_rng(9250+mode)
    H=np.zeros((5,5,5),int)
    for j,k in combinations_with_replacement(range(5),2):
        if mode==0:steps=[i%2*2 for i in range(4)]
        elif mode==1:steps=[(2*i+j+k)%4 for i in range(4)]
        else:steps=R.integers(4,size=4).tolist()
        if (j,k)==(0,0):steps[:2]=[0,2]
        for l,s in enumerate(steps):
            H[j,k,l+1]=H[k,j,l+1]=idx[s,H[j,k,l]]
    return H
def enlarge(a,H):
    n=a.shape[1];m=n*9
    p=np.empty((3,m,m,m),dtype=np.uint8)
    i=np.arange(m)
    r=(i+4)%9;d=(i+8)%9
    u=(i+4)//9%n;v=(i+8)//9%n
    for j in range(3):
        b=a[j].swapaxes(2-j,2)
        y=p[j].swapaxes(2-j,2)
        for z in range(m):
            y[z]=moves[H[abs(d[z]-4),abs(d[:,None]-4),np.minimum(r,8-r)],b[v[z],v[:,None],u]]
    return p
def marginal(mode):
    H=table9(mode);ix=np.r_[0:5,3:-1:-1]
    Q=np.mean(np.eye(N)[moves[H[np.ix_(abs(np.arange(9)-4),abs(np.arange(9)-4),ix)].ravel()]],axis=0)
    pi=np.eye(N)[0]
    ts=[]
    for j in range(100):
        pi=pi@Q
        ts.append(abs(pi-1/N).sum()/2)
    print('mode TV 1,2,3,4,5 threshold',mode,ts[:5],next((i+1 for i,u in enumerate(ts)if u<.01),None),flush=True)
def allgrid(mode,k=2):
    a=build(0)
    for j in range(k):a=enlarge(a,table9(mode))
    audit(a)
    n=a.shape[1]
    v=[];mean=np.zeros((n//2,)*3);rmax=0;Q=0
    for g in range(N):
        t,r,z=reduced(a,g)
        v.append(t);rmax=max(rmax,r);Q=max(Q,np.mean(z*z))
    a0=np.array(v)
    w=np.concatenate([np.linalg.eigvalsh(V0.T@(a0[:,None]*V0))for V0 in Vblocks])
    gamma=4*T.min()*(np.sin(np.pi/n)*n/2.5)**2
    s=mass.max()*(np.sqrt(Q)+np.sqrt(rmax/gamma))**2/(1-mass.max()/gamma)+rmax
    low=max(0,1-np.sqrt((w.min()+s)/(a0.mean()-s)),np.sqrt(max(0,w.max()-s)/(a0.mean()+s))-1)
    high=max(1-np.sqrt(max(0,w.min()-s)/(a0.mean()+s)),np.sqrt((w.max()+s)/(a0.mean()-s))-1)
    print('grid n mode speed range gap lower upper',n,mode,np.sqrt(a0.mean()),np.sqrt(a0.min()),np.sqrt(a0.max()),fast(a0)[9],low,high,flush=True)
    np.savetxt(f'fast{n}_{mode}.txt',a0)
if __name__=='__main__':
 for m in range(4):marginal(m);allgrid(m,1)
 for m in [2,3,1,0]:allgrid(m)
