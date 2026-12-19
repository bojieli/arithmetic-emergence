from stationary import *
def check(f):
 d=np.load(f);X=d['A'];w=float(d['w']);r=d['r'];h=.5;N=X.shape[1]//2
 a=unpack(X);kernel0=kernel(X)[0]
 ntime=32
 z=np.arange(5)[None,None,None,None,:];t=np.arange(ntime)[:,None,None,None,None]
 phase=4*np.pi*z/5-2*np.pi*t/ntime
 q=sum((ax[::40,lookup].reshape(1,-1,5,5,1)*np.exp(1j*j*phase)).real for j,ax in a.items())
 g=q*q
 x,y,z=np.indices((5,5,5))
 F=4*g
 for s in [-1,1]:
  F-=g[:,:, (x+s)%5,y,z]+g[:,:,x,(y+s)%5,(z+s*x)%5]
  mean=g.mean(-1,keepdims=True)
  for k in (2,3):F+=np.roll(mean,s,k)-np.roll(mean,2*s,k)
 real=F*q/16
 direct=[(real*np.exp(-1j*j*phase)).mean((0,4)).reshape(len(r[::40]),25)[:,sub] for j in range(N+1)]
 K=np.stack([direct[0].real]+[p for j in range(1,N+1) for p in [direct[j].real,direct[j].imag]],axis=1)
 U=X.copy();U[:,0]-=1;U*=r[:,None,None]
 B=lap(r,w,h,N,X[-1,0].mean())
 error=kernel0+(B@U.ravel()).reshape(X.shape)/r[:,None,None]
 print(f,'force',np.max(abs(K-kernel0[::40])),'residual',np.max(abs(error)),'pin',X[10,2,0])
if __name__=='__main__':
 replace(1)
 for f in sorted(glob.glob('alt_*_1000_4.npz')):check(f)
