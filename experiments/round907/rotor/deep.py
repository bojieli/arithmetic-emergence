from aligned import *
from scipy.fft import dst,idst,dct,idct
# n=2m. Apply unit x gradient. Reflection planes at coordinates 0.5 and m+0.5.
# potential corrector odd in x and even in y. Keep vertex coords 1..m each.
def reduced(a,show=False):
    n=a.shape[1];m=n//2
    bx=a[0,1:m+1,:m+1]
    by=a[1,1:m,1:m+1]
    def grad(z):
        return (np.concatenate((2*z[:,:1],np.diff(z,axis=1),-2*z[:,-1:]),axis=1),
            np.diff(z,axis=0))
    def div(x,y):
        v=-np.diff(x,axis=1)
        v[:-1]-=y;v[1:]+=y
        return v
    # mixed boundary conditions sine x cosine y
    l=4*np.sin(np.pi*np.arange(m+1)/n)**2
    den=1/(l[1:]+l[:-1,None])
    def inv(z):
        k=dst(dct(z,axis=0,norm='ortho'),axis=1,norm='ortho')
        return idct(idst(den*k,axis=1,norm='ortho'),axis=0,norm='ortho')
    def energy(z):
        x,y=grad(z)
        x+=1
        xx=x*x*bx;xx[:,[0,-1]]*=.5
        return (xx.sum()+(y*y*by).sum())/(m*m)
    z=np.zeros((m,m))
    r=-div(bx,0*by);p=inv(r)
    rr=(r*p).sum()
    for it in range(55):
        x,y=grad(p)
        Hp=div(bx*x,by*y)
        step=rr/(p*Hp).sum()
        z+=step*p
        r-=step*Hp
        w=inv(r)
        nn=(r*w).sum()
        if nn<1e-10*m*m: break
        p=w+(nn/rr)*p
        rr=nn
    x,y=grad(z)
    r=div(bx*(x+1),by*y)
    err=(r*inv(r)).mean()/T.min()
    phi=energy(z)
    assert err<1e-9
    if show:return phi,err,z
    return phi,err
if __name__=='__main__':
 for n in [64,256,500,1000,2000]:
    for method in ['aligned']:
        p=aligned(n)
        if n<=256:
            y=np.load(f'aligned{n}.npy')
        for g in [0,25,50,75,100]:
            value,err=reduced(T[p,g])
            if n<=256:assert abs(y[g,0]-value)<1e-9
            print(n,g,method,value,err,np.sqrt(value),np.sqrt(value)/target-1,flush=True)
