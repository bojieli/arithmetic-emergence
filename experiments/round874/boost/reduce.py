import numpy as np,sys
from init import data
ids,_=data('tour')
m=(4*np.eye(125)-np.eye(125)[ids[:,1:]].sum(1))/8
w,V=np.linalg.eigh(m);V=V[:,abs(w-.1727457514)<1e-8]
assert V.shape==(125,14)
h,T=float(sys.argv[1]),int(sys.argv[2]);src=sys.stdin.buffer
nr,nz,frames,step,taps=np.frombuffer(src.read(20),dtype='i')
assert frames==T
z=(np.arange(taps)-taps//2)*h*step
twiddle=np.exp(4j*np.pi*np.arange(5)/5)/5
region=np.abs(z)<=180
bank=np.lib.format.open_memmap(sys.argv[3]+".bank.npy",mode="w+",dtype="f4",shape=(T+1,125,int(region.sum())))
for t in range(T+1):
 x=np.frombuffer(src.read(8*125*taps),dtype='d').reshape(125,taps)
 bank[t]=x[:,region]
 a=np.einsum('ijk,j->ik',x.reshape(25,5,taps),twiddle)
 y=V.T@x
 p=np.sum(y*y,axis=0)
 if t:
  v=y-prev
  p=(p+old)*.5+(v*v).sum(0)/.407**2
 else:v=np.zeros_like(y)
 prev=y;old=(y*y).sum(0)
 k2=(abs(a)**2).sum(0)
 def measure(p):
  c=(p*z).sum()/p.sum();r=np.sqrt((p*(z-c)**2).sum()/p.sum())
  return c,r,p.sum()
 c,r,power=measure(p)
 center=c if not t else c+.5*(c-last)
 last=c
 j=int(np.floor(center/(h*step)))+taps//2
 sel=np.arange(j-2,j+4)
 sig=np.zeros(125)
 for k in sel:
  q=z[sel[sel!=k]]
  sig+=x[:,k]*np.prod((center-q)/(z[k]-q))
 assert np.isfinite(sig).all()
 vol=np.frombuffer(src.read(38*721*8),dtype='d').reshape(38,721)
 if t==0:history=[]
 history.append(vol)
 print(t,center,*sig,*measure(k2),*measure(p),*measure(old))
assert not src.read(1)

np.save(sys.argv[3],np.array(history))
