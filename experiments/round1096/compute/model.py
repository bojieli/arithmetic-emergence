import sys,subprocess,time
from pathlib import Path
import numpy as np
from scipy.special import ndtr
sys.path.insert(0,'../../round600/abelian')
from bands import make,kernels
M,C=make(1)
prev=Path('../../round1093/compute')
s=np.load(prev/'alt.npz')
v=s['v'];cases=s['scenarios'];media=s['media'].reshape(-1,2,125)
assert np.allclose(M@v,.129194*v,atol=1e-5)
vc=kernels(C)[1][1]/np.sqrt(10)
sign=np.array([[-1,-1],[-1,1],[1,-1],[1,1]])
Y=sign.prod(1)
refine=np.arange(24,88,12)
def old(j):
    return np.load(prev/f'alt/{(j-48)//8}_main.npy')[j%8,:,:,0,16:]
def rotate(j,seed,ordered=False):
    m=media[j-48]
    idx=np.unique(m.T if ordered else np.sort(m.T,axis=1),axis=0,return_inverse=True)[1].reshape(-1)
    rng=np.random.default_rng(seed);U=np.eye(125)
    for t in np.unique(idx):
        k=np.where(t==idx)[0]
        a=np.stack([np.ones(len(k)),v[k]])
        _,d,u=np.linalg.svd(a)
        W=u[sum(d>1e-10):].T
        r=W.shape[1]
        if r:
            R,L=np.linalg.qr(rng.normal(size=(r,r)))
            R=R*np.sign(np.diag(L))[None,:]
            U[np.ix_(k,k)]+=W@(R-np.eye(r))@W.T
    return U
def law(j,key):
    if key=='native':return M,v
    if key=='abelian':return C,vc
    if key=='fixed':return C,v
    Q=rotate(j,1096,True) if key=="ordered" else rotate(j,int(key))
    return Q@M@Q.T,v
def simulate(j,key,inv,rate,which):
    n=80*inv
    A,w=law(j,key)
    k=1/np.mean(1/media[j-48],0)
    X=(np.arange(n)-n//2)/inv
    packets=[]
    for _,a,b,z in cases[which]:
        p=X[None,:]-np.array([-a,b])[:,None]
        f=np.cos(z*p)*np.cos(np.minimum(abs(p)/5,1)*np.pi/2)**2*(abs(p)<5)
        f*=np.sqrt(2*inv*.014/np.sum(f*f,axis=1))[:,None]
        packets.extend(sign@f)
    data=np.array([n,rate,len(packets)],'i').tobytes()+A.tobytes()+w.tobytes()+k.tobytes()+np.array(packets).tobytes()
    out=subprocess.run(['./chain'],input=data,stdout=subprocess.PIPE,check=True)
    y=np.frombuffer(out.stdout,'d').reshape(len(which),4,57)
    assert np.max(abs(y))<1
    return y
def fit(x,s=.002):
    t=x[:24].reshape(-1,57)
    center=t.mean(0)
    t=t-center
    w=np.linalg.solve(t.T@t/len(t)+s*s*np.eye(57),t.T@np.tile(Y,len(t)//4)/len(t))
    return center,w/np.linalg.norm(w)
def test(x,f):
    c,w=f
    return ndtr(((x-c)@w)*Y/.002)
def parity(x):return np.mean(x*Y[None,:,None],axis=1)
def relative(a,b):return np.linalg.norm(a-b)/np.linalg.norm(b)
keys=['native','abelian','fixed','1096','1097']
if __name__=='__main__':
    j=int(sys.argv[1]);key=sys.argv[2]
    t=time.time()
    inv=int(sys.argv[3])if len(sys.argv)>3 else 5
    y=simulate(j,key,inv,4*inv,np.arange(120))
    print(j,key,'base seconds',time.time()-t,flush=True)
    np.save(f'{j}_{key}.npy',y)
    if key=='native':
        true=old(j)
        print('relative parity',relative(parity(y),parity(true)),'RMS',np.mean((y-true)**2)**.5)
        for x in [y,true]:
            print('native scores',test(x[24:88],fit(x)).mean(),test(x[88:],fit(x)).mean())
    z=simulate(j,key,2*inv,8*inv,refine)
    np.save(f'{j}_{key}_fine.npy',z)
    print(j,key,'total seconds',time.time()-t,flush=True)
