import sys,subprocess,numpy as np
from pathlib import Path
from scipy.special import roots_legendre
from retarded import m,A,W
root=Path(sys.argv[1])
def tilted(rho,z,v,tag='rest'):
    row=np.column_stack([rho,z,v*np.ones_like(rho)]).astype('d')
    path='rest.bin' if tag=='rest' else root/(tag+'.bin')
    y=np.frombuffer(subprocess.check_output([root/'audit',path],input=row.tobytes()),dtype='d').reshape(-1,2,5)
    return y
def rigid(rho,z,v):
    g=1/np.sqrt(1-v*v); Z=g*z
    B=A*np.exp(-.5*(rho**2+Z**2)/W**2)
    th=2*np.pi*np.arange(5)[None,:]/5+m*v*Z[:,None]
    return np.stack([B[:,None]*np.cos(th),g*B[:,None]*(m*np.sin(th)+v*Z[:,None]/W**2*np.cos(th))],axis=1)
def compare(v):
    u,wr=roots_legendre(400)
    r=300*(1+u)
    u,wa=roots_legendre(160)
    R,U=np.meshgrid(r,u,indexing='ij')
    r=R.ravel();mu=U.ravel()
    w=(np.outer(wr,wa)*R**2).ravel()
    rho=r*np.sqrt(1-mu**2);z=r*mu*np.sqrt(1-v*v)
    y=tilted(rho,z,v)
    a=rigid(rho,z,v)
    def norm(x):return np.sqrt(np.sum(w[:,None]*np.mean(x*x,axis=2),axis=0))
    print('v',v,'relative rms field and derivative')
    for tag in ['rigid','coarse','half','fine']:
        z1=a if tag=='rigid' else tilted(rho,z,v,tag)
        print(tag,norm(z1-y)/norm(y),'max',abs(z1-y).max(axis=(0,2)))
    h=np.fft.rfft(y-a,axis=-1)/5
    power=np.sum(w[:,None,None]*abs(h)**2,axis=0)*np.array([1,2,2])
    print('fractional squared difference by harmonic',power/power.sum(1)[:,None])
    a0=abs(tilted(np.array([0.,10.,0.]),np.array([0.,0.,650.]),v)-rigid(np.array([0.,10.,0.]),np.array([0.,0.,650.]),v))
    print('center and tail',a0.max());assert a0.max()<1e-9
for v in [0.,.2,.3]:compare(v)
