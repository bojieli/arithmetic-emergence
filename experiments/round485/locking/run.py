import numpy as np,subprocess
from pathlib import Path
z=np.arange(5)
U=np.roll(np.eye(5),1,axis=1)
def basis(k):
    M=(np.diag(4-2*np.cos(2*np.pi*k*z/5))-U-U.T)/8
    w,a=np.linalg.eigh(M)
    a=a[:,0]*np.sign(a[:,0].sum())
    return w[0],np.array([np.outer(a,np.cos(2*np.pi*k*z/5)),np.outer(a,np.sin(2*np.pi*k*z/5))])*np.sqrt(.4)
mass,B=zip(*(basis(k) for k in [1,2]))
B=np.stack(B)
modes=np.array([1,2,3,4,6,8,10])
C=2*np.pi*(z[:,None]-z[None,:])/5
W=[np.cos(k*C)*(.4 if k else .2) for k in range(3)]
def prep(n,seed,E):
    rng=np.random.default_rng(seed)
    r=np.arange(n)/n
    phi=2*np.pi*np.arange(1,13)[:,None]*r
    F=np.vstack((np.cos(phi),np.sin(phi))).T
    p=((F@rng.normal(size=(24,2)))@B[1].reshape(2,25)*np.sqrt(12.5)+.01*F@rng.normal(size=(24,25))).reshape(n,5,5)
    return p*np.sqrt(2*E/np.mean(p*p))
def run(n,dt,v,E,seed,probe=None,warm=400):
    p=prep(n,seed,E)
    shape=np.cos(2*np.pi*modes[:,None]*np.arange(n)/n)
    if probe is not None:shape=shape[probe:probe+1]
    P=np.vstack((p,*(shape.sum(0)[:,None,None]*b for b in B[:,0])))
    s=subprocess.check_output(['./response',str(n),str(dt),*map(str,v),str(warm)],input=P.tobytes()+B[:,0].copy().tobytes())
    a=np.frombuffer(s,float)
    x,p=np.hstack((a[:(warm//20+1)*n*50],a[-n*50:])).reshape(-1,2,n,5,5).transpose(1,0,2,3,4)
    y=a[(warm//20+1)*n*50:-n*50].reshape(201,2,7)
    b=x*x
    V=((b-np.roll(b,1,2))**2+(b-b[:,:,z[:,None],(z[None,:]+z[:,None])%5])**2).mean((1,2,3))/64
    K=np.array([.5*((p@w)**2).mean((1,2,3)) for w in W]).T
    for w,c in zip(W,[1,*v]):
        d=(np.roll(x,1,1)-x)@w
        V+=.5*(c*n/256)**2*(d*d+(np.roll(d,1,1)-d)**2/12).mean((1,2,3))
    return y,np.column_stack([V+K.sum(1),K])
def batch(n,dt,v,E,probe=None,warm=400,count=8):
    label={.8:'lo',1:'eq',1.2:'hi'}[v[0]]
    filename=Path('traces')/f'{label}_{E}_{n}_{dt}_{probe}_{warm}.npz'
    if filename.exists() and not __import__("os").getenv("R485_REBUILD"):return
    data=[run(n,dt,v,E,i,probe,warm) for i in range(1,1+(1 if E==0 else count))]
    y,e=map(np.stack,zip(*data))
    np.savez_compressed(filename,y=y,e=e,v=v,E=E,n=n,dt=dt,probe=-1 if probe is None else probe,warm=warm)
    print(filename,'err',abs(e[:,:,0]-E).max()/max(E,1e-20),flush=True)
if __name__=='__main__':
    Path('traces').mkdir(exist_ok=True)
    for n,dt in [(128,.1),(128,.05),(256,.05)]:
        for E in [0,1e-5,1e-3]:
            for v in [(.8,1.2),(1.,1.),(1.2,.8)]:batch(n,dt,v,E)
