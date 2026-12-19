from pathlib import Path
import numpy as np,sys
f=Path(sys.argv[1])
y=np.memmap(f,dtype=float,mode='r',shape=(f.stat().st_size//1000,25,5))
inv=(-np.arange(5)%5)
perm=np.arange(25).reshape(5,5)[inv][:,inv].ravel()
L=50000
window=np.hanning(L);window/=window.sum()
N=64
freq=np.fft.fftfreq(L,20)*2*np.pi
out=[]
for b in range(0,len(y)-L+1,L):
 a=np.fft.fft(y[b:b+L],axis=-1)[:,:,:3]/5
 row=[]
 for k in range(3):
  for sig in [1,-1]:
   v=(a[:,:,k]+sig*a[:,perm,k])/2
   x=np.fft.fft(window[:,None]*v,axis=0)
   z=np.linalg.norm(x,axis=1)
   best=[]
   for i in range(N):
    p=z.argmax()
    best.append(np.r_[freq[p],z[p],x[p]])
    z[(p+np.arange(-6,7))%L]=0
   row.append(best)
 out.append(row)
np.savez_compressed(f.stem+'_spectrum.npz',spectrum=out)
print(f,len(out))
