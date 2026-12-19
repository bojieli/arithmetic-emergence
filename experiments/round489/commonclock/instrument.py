import numpy as np
from pathlib import Path
from test import radial,phases
def features(w):
 x=np.arange(5)
 U=np.roll(np.eye(5),1,axis=0)
 modes=np.fft.fft(w,axis=2,norm='ortho')
 total=(abs(w)**2).sum(axis=(1,2))
 p=(abs(modes)**2).sum(axis=1)/total[:,None]
 f=p[:,1]+p[:,4];g=p[:,2]+p[:,3]
 low=np.zeros(len(w))
 for j in range(5):
    # W sums with exp(+4πiz/5), so the underlying field has k_z=−2
    vec=np.linalg.eigh(np.diag(4-2*np.cos(2*np.pi*(j-2*x)/5))-U-U.T)[1][:,0]
    low+=abs(modes[:,:,j]@vec)**2/total
 rho=(abs(w)**2)/total[:,None,None]
 return np.stack([f,g,(rho**2).sum((1,2)),(rho**3).sum((1,2)),1-low,f*f,f*g,g*g],axis=1)
def model(tag,W,c,rad):
 t=np.arange(len(W))*2
 lo,hi=(3000,9000) if rad else (0,1000)
 if t[-1]<=hi:return
 train=(t>=lo)&(t<hi)
 phi=phases(W.reshape(len(W),-1)/np.linalg.norm(W.reshape(len(W),-1),axis=1)[:,None])[1]
 err=phi-np.polyval(np.polyfit(t[train],phi[train],1),t)
 f=features(W)
 f-=f[train].mean(axis=0)
 F=np.vstack([np.zeros(8),np.cumsum(f[:-1]+f[1:],axis=0)])
 F-=F[train].mean(axis=0)
 if c is None:
    fit=(t>=hi)&(t<25000)
    x=F[fit];y=err[fit]
    c=np.linalg.solve(x.T@x+len(y)*1e4*np.eye(8),x.T@y)
    print('coeffs',c)
 test=t>=(25000 if rad else hi)
 adj=err-F@c
 print(tag,t[-1],max(abs(err[test])),max(abs(adj[test])),max(abs(adj[t>=hi])),adj[-1],max(abs(np.diff(phi-F@c))))
 return c
if __name__=='__main__':
 c=model('base',radial('base'),None,True)
 for tag in ('half','dt','zero'):model(tag,radial(tag),c,True)
 for p in sorted(Path('frozen').glob('*.npz')):model(p.stem,np.load(p)['W'],c,False)
