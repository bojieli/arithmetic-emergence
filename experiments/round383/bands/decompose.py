from pathlib import Path
import numpy as np,sys
from scipy.fft import fftn
steps=[1,4,6,9,11,14,16]
weights=np.array([73920,13860,-9240,-2464,2016,264,-231])/78125
def plane(k):return (2-2*sum(a*np.cos(j*k) for j,a in zip(steps,weights)))/8
def g(k):
 d=2-2*np.cos(5*k)
 return d/25+d*d/300
def basis(r):
 x=2*np.pi*np.fft.fftfreq(20)/5
 y=2*np.pi*np.fft.fftfreq(100)
 s=np.arange(5)
 h=np.zeros((20,100,5,5),complex)
 h[:,:,s,s]=.25+plane(y[:,None]+2*np.pi*r*s/5)
 for j,a in zip(steps,weights):
    h[:,:,s,(s+j)%5]-=a*np.exp(1j*x[:,None,None]*j)/8
    h[:,:,s,(s-j)%5]-=a*np.exp(-1j*x[:,None,None]*j)/8
 assert abs(h-h.conj().swapaxes(-1,-2)).max()<1e-12
 val,v=np.linalg.eigh(h)
 w2=val[:,:,None,:]+g(x)[:,None,None,None]+g(y)[None,:,None,None]+(g(y)+plane(y))[None,None,:,None]
 return w2,v,np.exp(-1j*x[:,None,None,None]*s)
def physical(q,p,r):
 # Independent real-space quadratic energy on the periodic crop
 H=.75*q.copy()
 for j,a in zip(steps,weights):
    for t in [j,-j]:
        H-=a/8*(np.roll(q,-t,0)+np.roll(q,-t,2)+np.roll(q,-t,1)*np.exp(2j*np.pi*r*t*np.arange(100)[:,None,None]/5))
 e=np.vdot(p,p).real+np.vdot(q,H).real
 for i in range(3):
    v=q-np.roll(q,5,i)
    w=v-np.roll(v,-5,i)
    e+=np.vdot(v,v).real/25+np.vdot(w,w).real/300
 return e
def read(path,r,basisdata):
 w2,v,phase=basisdata
 data=np.fromfile(path,'<f4').view(np.complex64).reshape(100,100,100,2)
 results=[]
 for L in [32,22]:
    a=np.cos(np.pi/2*np.clip((abs(np.arange(100)-50)-L)/(49-L),0,1))**2
    window=a[:,None,None]*a[None,:,None]*a[None,None,:]
    q,p=[data[...,i]*window for i in range(2)]
    def split(u):
        f=fftn(u.reshape(20,5,100,100).transpose(0,2,3,1),axes=(0,1,2),norm='ortho')*phase
        return abs(np.einsum('xywa,xyab->xywb',f,v.conj()))**2,abs(f@v[0,0].conj())**2
    m,m0=split(q);j,j0=split(p)
    e=(m*w2+j).sum(axis=(0,1,2))
    e0=(m0*w2[0,0,0]+j0).sum(axis=(0,1,2))
    if L==32:
        err=abs(e.sum()/physical(q,p,r)-1)
        assert err<1e-10,err
    results.append((e.sum(),e/e.sum(),e0[3]/e0.sum()))
 return results,err
np.set_printoptions(precision=5)
for r,d in enumerate(sys.argv[1:],1):
 h=basis(2*r)
 for meta in sorted(Path(d).glob('t*.json')):
    name=meta.stem
    paths=[meta.with_name(name+f'_{t}.raw') for t in [80,120,160]]
    if not all(p.exists() for p in paths):continue
    group=[]
    for p in paths:
        res,err=read(p,2*r,h)
        (e,share,approx),(_,tight,_)=res
        print(p.name,'sum',e,'shares',share,'tight and zero fourth',tight[3],approx,'err',err,flush=True)
        group.append([share[3],tight[3],approx])
    print(name,'average fourth',np.mean(group,axis=0),flush=True)
