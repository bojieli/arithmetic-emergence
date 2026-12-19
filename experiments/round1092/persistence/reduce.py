from pathlib import Path
import numpy as np,sys,os
def reduce(p):
 dest=Path('compact')/p.name
 if dest.exists():return
 d=np.load(p)
 W=d['W'];z=d['z']
 h=z[1]-z[0]
 E=np.load(p.with_suffix('.energy.npy'),mmap_mode='r')
 n,m,L=E.shape
 assert W.shape==(901,25,L) and n==91
 ft=np.fft.rfft(E,axis=-1)
 def sphere(R):
  r=h*np.arange(m)[:,None]
  w=np.maximum(0,np.minimum((r+.5*h)**2,R*R-z[None,:]**2)-np.maximum(r-.5*h,0)**2)*np.pi*h
  w=np.roll(w,-(L//2),axis=-1)
  return np.fft.irfft(np.einsum('ijk,jk->ik',ft,np.fft.rfft(w)),n=L)
 s=sphere(36)
 q=np.argmax(s,axis=1)
 e=np.array([f[np.arange(n),q] for f in [sphere(24),s,sphere(60)]])
 energy=z[q]
 I=np.sum(abs(W)**2,axis=1);i=np.arange(len(W))
 j=I.argmax(1)
 assert np.min(j)>4 and np.max(j)<L-5
 l,m,r=I[i,j-1],I[i,j],I[i,j+1]
 peak=z[j]+.5*h*(l-r)/(l+r-2*m)
 centroid=I@z/I.sum(axis=1)
 def clock(track):
  k=np.searchsorted(z,track)-1
  assert 3<=k.min() and k.max()+4<L
  y=(track-z[k])/h
  x=0
  for a in range(-3,5):
   u=np.prod([(y-b)/(a-b) for b in range(-3,5) if b!=a],axis=0)
   x+=W[i,:,k+a]*u[:,None]
  amp=np.linalg.norm(x,axis=1)
  t=np.sum(x[1:]*x[:-1].conj(),axis=1)/(amp[1:]*amp[:-1])
  return np.array([track,amp,np.r_[0,np.angle(t).cumsum()],np.r_[1,abs(t)]])
 result=np.array([clock(peak),clock(centroid)])
 assert np.all(np.isfinite(result)) and e.min()>0
 np.savez_compressed(str(dest)+'.tmp',data=result,en=e,energy=energy,edge=z[-1])
 os.replace(str(dest)+'.tmp.npz',dest)
Path('compact').mkdir(exist_ok=True)
for p in sorted(Path('.').glob('*_900_*.npz')):reduce(p)
