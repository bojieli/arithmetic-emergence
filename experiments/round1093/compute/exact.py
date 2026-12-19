from sources import *
from scipy.sparse.linalg import LinearOperator,cg
from scipy.fft import irfft,rfft
D=np.load('media.npz')['media'].reshape(-1,125,125)
def exact(t,h=.02):
    val,u=np.linalg.eigh(M)
    out=[];res=0
    A=t
    N=len(A)
    lam=4*np.sin(np.pi*np.arange(N//2+1)/N)**2
    lam[0]=np.inf
    for mu in np.unique(np.round(val,10)):
        basis=u[:,np.round(val,10)==mu]
        m=basis.shape[1]
        def step(z):return np.roll(z,-1,0)-z
        def adj(z):return np.roll(z,1,0)-z
        def graph(a):
            q=a.reshape(N,125,m)
            return (q*4-sum(q[:,id,:] for id in ids.T))/8
        def apply(z):
            y=z.reshape(N,125,m)
            return adj(A[:,:,None]*step(y))+h*h*(graph(y)-mu*y)
        def pre(z):return irfft(rfft(z,axis=0)/lam[:,None,None],n=N,axis=0)
        rhs=-adj(A[:,:,None]*basis[None,:,:])
        # Simultaneous shifted solve with same mass block and independent step lengths.
        x=np.zeros_like(rhs)
        r=rhs.copy()
        p=pre(r);red=lambda a,b:np.sum(a*b,axis=(0,1))
        rr=red(r,p)
        for it in range(110):
            if not np.any(rr>1e-19):break
            ap=apply(p)
            a=rr/np.maximum(red(p,ap),1e-100)
            x+=p*a
            r-=ap*a
            y=pre(r)
            nv=red(r,y)
            p=y+p*(nv/np.maximum(rr,1e-100))
            rr=nv
        res=max(res,np.max(abs(rhs-apply(x))))
        K=basis.T@(A.mean(0)[:,None]*basis)-np.einsum('ijk,ijl->kl',rhs,x)/N
        assert np.max(abs(K-K.T))<1e-8
        out.extend(np.sqrt(np.linalg.eigvalsh((K+K.T)/2)))
    return out,res
if __name__=='__main__':
    print('id,c0,gap,gaprms,residual',flush=True)
    data=np.genfromtxt('speed.csv',names=True,delimiter=',',dtype=None,encoding='utf-8')
    for j,x in enumerate(D):
        if j<8 or j>=40:x=x[:1]
        if 32<=j<40:x=x[:5]
        z,r=exact(x)
        gap=np.array(z)/z[0]-1
        k=max(abs(gap))
        assert data[j]['gaplo']-1e-8 <=k<=data[j]['gaphi']+1e-8
        print(j,z[0],k,np.sqrt(np.mean(gap**2)),r,sep=',',flush=True)
