import numpy as np,sys
h,T=float(sys.argv[1]),int(sys.argv[2]);src=sys.stdin.buffer
nr,nz,frames,step,taps=np.frombuffer(src.read(20),dtype='i')
assert frames==T
z=(np.arange(taps)-taps//2)*h*step
twiddle=np.exp(4j*np.pi*np.arange(5)/5)/5
for t in range(T+1):
 x=np.frombuffer(src.read(8*125*taps),dtype='d').reshape(25,5,taps)
 a=np.einsum('ijk,j->ik',x,twiddle)
 p=np.sum(abs(a)**2,axis=0)
 center=(p*z).sum()/p.sum()
 j=int(np.floor(center/(h*step)))+taps//2
 sel=np.arange(j-2,j+4)
 sig=np.zeros((25,5))
 for k in sel:
  q=z[sel[sel!=k]]
  sig+=x[:,:,k]*np.prod((center-q)/(z[k]-q))
 assert np.isfinite(sig).all()
 print(t,center,*sig.ravel())
assert not src.read(1)
