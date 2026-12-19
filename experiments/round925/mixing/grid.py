from grow import *
from scipy.fft import dst,idst,dctn,idctn
def reduced(a,g):
    n=a.shape[1];m=n//2
    bx=T[a[0,1:m+1,1:m+1,:m+1],g]
    by=T[a[1,1:m+1,1:m,1:m+1],g]
    bz=T[a[2,1:m,1:m+1,1:m+1],g]
    def grad(z):
        return (np.concatenate((2*z[:,:,:1],np.diff(z,axis=2),-2*z[:,:,-1:]),axis=2),
            np.diff(z,axis=1),np.diff(z,axis=0))
    def div(x,y,z):
        v=-np.diff(x,axis=2)
        v[:,:-1]-=y;v[:,1:]+=y
        v[:-1]-=z;v[1:]+=z
        return v
    l=4*np.sin(np.pi*np.arange(m+1)/n)**2
    den=1/(l[1:]+l[:-1,None]+l[:-1,None,None])
    def inv(z):
        k=dst(dctn(z,axes=(0,1),norm='ortho'),axis=2,norm='ortho')
        return idctn(idst(den*k,axis=2,norm='ortho'),axes=(0,1),norm='ortho')
    def energy(z):
        x,y,w=grad(z)
        x+=1
        xx=x*x*bx;xx[:,:,[0,-1]]*=.5
        return (xx.sum()+(y*y*by).sum()+(w*w*bz).sum())/(m**3)
    z=np.zeros_like(bx[:,:,1:])
    r=np.diff(bx,axis=2)
    p=inv(r)
    rr=(r*p).sum()
    for it in range(55):
        x,y,w=grad(p)
        Hp=div(bx*x,by*y,bz*w)
        if rr==0:break
        step=rr/(p*Hp).sum()
        z+=step*p
        r-=step*Hp
        w=inv(r)
        nn=(r*w).sum()
        if nn<1e-10*m**3: break
        p=w+(nn/rr)*p
        rr=nn
    x,y,w=grad(z)
    r=div(bx*(x+1),by*y,bz*w)
    err=(r*inv(r)).mean()/T.min()
    phi=energy(z)
    assert err<1e-9
    return phi,err,z*(2.5/n)
def summary(k,mode='positive'):
    a=build(k,mode)
    n=a.shape[1]
    rows=[reduced(a,g)for g in range(N)]
    v=np.array([x[0]for x in rows])
    err=max(x[1]for x in rows)
    z=np.mean([x[2]for x in rows],axis=0)
    Q=max(((w-z)**2).mean() for _,_,w in rows)
    gamma=4*T.min()*(np.sin(np.pi/n)*n/2.5)**2
    s=mass.max()*(np.sqrt(Q)+np.sqrt(err/gamma))**2/(1-mass.max()/gamma)+err
    w=np.concatenate([np.linalg.eigvalsh(V0.T@(v[:,None]*V0))for V0 in Vblocks])
    low=max(0,1-np.sqrt((w.min()+s)/(v.mean()-s)),np.sqrt(max(0,w.max()-s)/(v.mean()+s))-1)
    high=max(1-np.sqrt(max(0,w.min()-s)/(v.mean()+s)),np.sqrt((w.max()+s)/(v.mean()-s))-1)
    print(n,mode,np.sqrt(v.mean()),np.sqrt(v.min()),np.sqrt(v.max()),fast(v)[9],low,high,s,Q,err,flush=True)
    np.savetxt(f'k{n}_{mode}.txt',v)
if __name__=='__main__':
 for k in [1,2,3,4]:
    summary(k)
    if k<4:summary(k,'one')
