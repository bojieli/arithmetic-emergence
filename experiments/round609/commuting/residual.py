from equilibrium import *
import glob
for f in sorted(glob.glob('*_[45]_500.npz')):
 if 'swap' in f:continue
 d=np.load(f);X,r,w=d['A'],d['r'],float(d['w']);a=mixed.unpack(X);N=len(a)//2;h=.5
 F,K=kernel(X)
 U=X.copy();U[:,0]-=1;U*=r[:,None,None]
 err=F+(lap(r,w,h,N,X[-1,0].mean())@U.ravel()).reshape(X.shape)/r[:,None,None]
 tail=np.sqrt(sum(2*4*np.pi*h*np.sum(abs(K[j])**2*r[:,None]**2*weights/5) for j in K if j>N))
 zz=np.arange(5);t=np.arange(36)
 phase=4*np.pi*zz[:,None]/5-2*np.pi*t[None,:]/36
 y=sum((a[j][::100,lookup,None,None]*np.exp(1j*j*phase)).real for j in a)
 y=np.tile(y[:,None],(1,5,1,1,1)).reshape(len(y),125,36)
 g=.5*y*(make(1)[1]@(y*y))
 direct=np.stack([np.mean(g.reshape(len(y),5,5,5,36)*np.exp(-1j*j*phase),axis=(1,3,4))[:,:3] for j in range(N+1)])
 delta=abs(direct-np.stack([K[j][::100] for j in range(N+1)])).max()
 print(f,'force',delta,'max',abs(err).max(),'tail',tail)
