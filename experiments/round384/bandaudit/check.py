from pathlib import Path
import numpy as np,sys
def basis(r):
    k=2*np.pi*np.arange(100)/100
    b=np.arange(5)
    ix=np.arange(20)[:,None]+20*b
    kx=k[ix]
    A=np.zeros((20,100,5,5),complex)
    A[:,:,b,b]=.5
    L=np.full(100,.25)
    for j,num in zip((1,4,6,9,11,14,16),(73920,13860,-9240,-2464,2016,264,-231)):
        c=num/(8*78125)
        A[:,:,b,b]-=2*c*np.cos(j*kx[:,None,:])
        L-=2*c*np.cos(j*k)
        for s in [-1,1]:
            A[:,:,(b+r*j*s)%5,b]-=c*np.exp(1j*k[:,None]*j*s)
    assert np.max(abs(A-A.conj().swapaxes(-1,-2)))<1e-13
    mu,U=np.linalg.eigh(A)
    gap=np.minimum(mu[:,:,3]-mu[:,:,2],mu[:,:,4]-mu[:,:,3])
    print('species',r//2,'gap',gap.min(),'maxgap',gap.max(),'mu4',mu[:,:,3].min(),mu[:,:,3].max(),flush=True)
    D=4*np.sin(2.5*k)**2
    C=D/25+D*D/300
    G=C[:20,None,None,None]+C[None,:,None,None]+C[None,None,:,None]
    return U,mu[:,:,None,:]+L[None,None,:,None],G
def spectral(x,U):
    f=np.fft.fftn(x,norm='ortho').reshape(5,20,100,100).transpose(1,2,3,0)
    return abs(np.einsum('xywa,xyab->xywb',f,U.conj()))**2
def share(x):return (x/x.sum())[3]
def audit(path):
    meta=path.stem.rsplit('_',1)
    s=np.loadtxt(path.with_name(meta[0]+'.dat'),usecols=75)[int(meta[1])]
    win=np.ones(100)
    ix=abs(np.arange(100)-50)
    win[ix>32]=.5+.5*np.cos(np.pi*np.minimum(1,(ix[ix>32]-32)/17))
    W=win[None,None,:]*win[:,None,None]*win[None,:,None]
    raw=np.fromfile(path,dtype='<c8').reshape(100,100,100,2)
    q,p=[spectral(W*raw[...,j],U) for j in (0,1)]
    A=(p+G*q).sum((0,1,2));B=(M*q).sum((0,1,2))
    vac=(A+B)/(A+B).sum()
    print(path.stem, 'S',round(s,5),'vacuum shares',vac,'total',sum(A+B),flush=True)
    return [share(A+B),share(A+B*(1+s)**2),min(share(A),share(B)),max(share(A),share(B)),share(q.sum((0,1,2))),share(p.sum((0,1,2)))]
np.set_printoptions(precision=9)
for i,d in enumerate(sys.argv[1:],1):
    U,M,G=basis(2*i)
    full=[]
    for f in sorted(Path(d).glob('t*.json')):
        files=sorted(Path(d).glob(f.stem+'_*.raw'))
        if len(files)!=3:
            print('pending',f.stem)
            continue
        ans=np.array([audit(p) for p in files])
        full.extend(ans)
        print('means',f.stem,np.mean(ans,axis=0),'largest center change',max(abs(ans[:,1]-ans[:,0])),flush=True)
    print('species snapshot minimum and maximum',i,np.min(full,axis=0),np.max(full,axis=0))
