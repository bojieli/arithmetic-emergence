import sys,subprocess,numpy as np
from pathlib import Path
sys.path.insert(0,'../../round1027/rate')
from fitrate import record,ref,lags,E
D=Path('../../round1027/rate')
beta=np.load(D/'coef.npy')
def iso(q):return np.load(f'../../round1008/joint/loaded_{q}_0.0625.npz')['0.0']
def read(q,z,a):
    y,H,_=record(a,z,np.zeros(len(a)),np.arange(len(a)))
    cor=y-H[:,:54]@beta['lmp'.index(q)]
    assert np.diff(cor).min()>0
    return np.stack([y,cor],1)[2096:2177].mean(0)-2136
exec('def derivative('+Path('../../round1002/restore/localobs.py').read_text().split('def derivative(')[1].split('def source(')[0])
def pull(q):
    global coeff
    z=iso(q)
    p,fields=ref(z)
    j=np.arange(len(z))
    def slopes(side):
        ix=(j+side).clip(8,len(z)-8)[:,None]+np.arange(-8,8)
        xi=p[ix];delta=xi[:,:,None]-xi[:,None,:]
        k=np.arange(16);delta[:,k,k]=1
        w=1/np.prod(delta,axis=2)
        w=w/w[j,j-ix[:,0]][:,None]
        d=p[:,None]-xi
        W=w/np.where(d==0,1,d)
        return np.einsum('ij,ijk->ik',W,fields[ix]-fields[:,None,:])
    J=.5*(slopes(0)+slopes(1))
    g=[]
    for k in range(5):
        coeff=lambda q:np.eye(5)[k]
        phi,f=derivative(z,q)
        g.append(f)
    weight=((j>=2096)&(j<=2176))/81
    e=np.cumsum(weight[::-1])[::-1][1:]/2
    a=np.r_[e,0]+np.r_[0,e]
    b=beta['lmp'.index(q)].reshape(9,6)
    x=a[:,None]*b[0]
    for row,d in zip(b[1:],lags[3]):
        x+=a[:,None]*row
        np.add.at(x,np.maximum(j-d,0),-a[:,None]*row)
    x[:,0]/=1+z.mean(1)
    out=weight[:,None]*J[:,0,None]*phi
    out-=x[:,0,None]*(1/125-J[:,6,None]*phi)
    for k in range(5):
        out-=x[:,k+1,None]*(g[k]-J[:,k+1,None]*phi)
    out[0]=0
    rng=np.random.default_rng(1033)
    v=rng.normal(size=z.shape)*.001;v[0]=0
    for h in [1.e-4,1.e-5,1.e-6]:
        d=(read(q,z+h*v,z)-read(q,z-h*v,z))/(2*h)
        print(q,h,d[1],np.sum(v*out),flush=True)
    return out[:2177]
if __name__=='__main__':
    q=sys.argv[1]
    obs=pull(q)
    sys.argv=['',q,'loaded','.0625']
    exec(Path('../../round1008/joint/simulate.py').read_text().split('z=np.load')[0])
    v=np.stack([obs[:,cl==k].sum(1)for k in range(65)],1)
    raw=subprocess.check_output(['./adj'],input=idx.astype('i').tobytes()+f.tobytes()+v.tobytes())
    np.save(q+'.npy',np.frombuffer(raw,'d').reshape(2,L))
