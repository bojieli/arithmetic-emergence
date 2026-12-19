from pathlib import Path
import sys,numpy as np
for f in sys.argv[1:]:
 p=Path(f)
 _,seed,h,dt=p.stem.split('_')
 t=np.arange(0,20000,2);win=np.hanning(len(t));win/=win.sum()
 inv=np.arange(25).reshape(5,5)[(-np.arange(5))%5][:,(-np.arange(5))%5].ravel()
 y=np.memmap(f,dtype=float,mode='r').reshape(-1,25,5)
 out=[]
 for b in range(0,len(y)-len(t)+1,len(t)):
  x=y[b:b+len(t)]/float(h)
  s=np.fft.fft(x,axis=-1)/5
  res=[]
  for j in [0,1,2]:
   v=s[:,:,2*j%5]
   r=np.fft.fft(win[:,None]*v,axis=0)
   w=np.fft.fftfreq(len(t),2)*2*np.pi
   sectors=[]
   for parity in [1,-1]:
    c=.5*(r+parity*r[:,inv])
    a=np.linalg.norm(c,axis=1)
    ix=np.flatnonzero((a>np.roll(a,1))&(a>np.roll(a,-1))&(w>=(-1.57 if j else 0)))
    ix=ix[np.argsort(-a[ix])[:16]]
    lines=np.zeros((16,2));lines[:len(ix)]=np.c_[w[ix],a[ix]]
    sectors.append(lines)
   res.append(sectors)
  def line(j,target,parity):
   x=s[:,:,2*j%5]
   x=(x+parity*x[:,inv])*.5
   def get(o):return (win*np.exp(-1j*o*t))@x
   f=target
   for step in [.00008,.00002,.000005,.000001]:
    fs=f+np.arange(-4,5)*step
    f=fs[np.argmax(np.linalg.norm((np.exp(-1j*fs[:,None]*t)*win)@x,axis=1))]
   return np.r_[f,get(f)]
  a=line(1,-.39606,1);w=-a[0].real
  lines=np.array([a,line(1,-w,-1),line(1,w-.0016,1),line(1,w-.00055,1),line(2,-w*.863,1)])
  out.append((b*2+10000,lines,res))
 tau,lines,peaks=zip(*out)
 np.savez_compressed(p.stem+'_r641',t=tau,lines=lines,peaks=peaks)
 print(f,len(out),flush=True)
