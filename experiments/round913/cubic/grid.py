import sys
sys.path.insert(0,'../../round734/local')
sys.path.insert(0,'../../round815/disorder')
from ensemble import *
import rotor
from scipy.fft import dst,idst,dctn,idctn
vertices,left,_,_=rotor.graph(4)
head,q=rotor.run(left,np.tile([0,2],(N,1)),np.zeros(N,int))
assert len(q)==250 and np.all(np.bincount(q)==2)
def reduced(n,g):
    m=n//2
    # octant vertex coordinates 1..m. g_0(x)=x therein. both right and left x crossing links needed.
    k=np.arange(m,dtype=np.int16)
    s=k[None,None,:]+k[None,:,None]+k[:,None,None]+3
    tab=T[q,g]
    b=tab[s%250]
    bx=np.concatenate((tab[(s[:,:,:1]-1)%250],b),axis=2)
    by=b[:,:-1];bz=b[:-1]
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
    z=np.zeros_like(b)
    r=np.diff(bx,axis=2)
    p=inv(r)
    rr=(r*p).sum()
    for it in range(55):
        x,y,w=grad(p)
        Hp=div(bx*x,by*y,bz*w)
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
def allg(n):
    rows=[reduced(n,g)for g in range(N)]
    a=np.array([x[0] for x in rows])
    r=max(x[1] for x in rows)
    z=np.mean([x[2]for x in rows],axis=0)
    d=max(((w-z)**2).mean()for _,_,w in rows)
    gamma=4*T.min()*(np.sin(np.pi/n)*n/2.5)**2
    e=mass.max()*(np.sqrt(d)+np.sqrt(r/gamma))**2/(1-mass.max()/gamma)+r
    w=np.concatenate([np.linalg.eigvalsh(v.T@(a[:,None]*v))for v in Vblocks])
    low=max(0,1-np.sqrt((w.min()+e)/(a.mean()-e)),np.sqrt((w.max()-e)/(a.mean()+e))-1)
    high=max(1-np.sqrt((w.min()-e)/(a.mean()+e)),np.sqrt((w.max()+e)/(a.mean()-e))-1)
    print(n,np.sqrt(a.mean()),np.sqrt(a.min()),np.sqrt(a.max()),fast(a)[9],low,high,e,d,r,flush=True)
    np.savetxt(f'k{n}.txt',a)
if __name__=='__main__':
 print('n speed min max projected lower upper coupling Q solver')
 for n in [16,32,64]:allg(n)
 for n in [128,256]:
    for g in [0,25,50,75,100]:
        k,r,z=reduced(n,g)
        print(n,g,k,np.sqrt(k),r,flush=True)
