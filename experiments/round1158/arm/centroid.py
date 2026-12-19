"""Additional centered detector and independent compact diagnostics."""
from pathlib import Path
import numpy as np,sys,os
import reduce
def measure(line):
 gpu,tag,T,h,dt,v,b,linear,pad=line.split()
 T=int(T);h=float(h);dt=float(dt);v=float(v);b=int(b)
 src=Path(tag+'.bin')
 dest=Path('compact')/(tag+'-centroid.npz')
 if not src.exists() or dest.exists():return
 a=np.memmap(src,dtype=float,mode='r')
 L=round(360/h);H=1+round(160/h);d=round(240/h);N=T//100+1
 e=a[1:1+N*H*(2*L+1)].reshape(N,H,-1)
 r=h*np.arange(H)[:,None]
 z=h*np.arange(-L,L+1)[None,:]
 w=np.pi*h*np.maximum(0,np.minimum((r+.5*h)**2,150**2-z*z)-np.maximum(r-.5*h,0)**2)
 ec=np.sum(e*(w*z),axis=(1,2))/np.sum(e*w,axis=(1,2))
 a=a[1+e.size:].reshape(T+1,2*d+1,-1)
 t=np.arange(T+1)
 centers=np.floor(t*v/h+.5)*h
 z=h*np.arange(-d,d+1)
 channel=0 if tag=="k1" else 5
 I=a[:,:,channel]**2+a[:,:,channel+1]**2
 centroid=I@z/I.sum(axis=1)
 def interp(q):
  x=d+q/h
  j=np.clip(np.floor(x).astype(int),3,2*d-4)
  out=np.zeros((len(q),2))
  for k in range(-3,5):
   w=np.prod([(x-j-l)/(k-l) for l in range(-3,5) if l!=k],axis=0)
   out+=a[t,j+k,channel:channel+2]*w[:,None]
  return out[:,0]+1j*out[:,1]
 # phase gradient via interpolated unit offsets
 q=interp(centroid)
 delta=t*v-centers
 grad=np.angle(interp(delta+.5)*np.conj(interp(delta-.5)))
 np.savez_compressed(str(dest)+'.tmp',center=centers+centroid,energy=centers[::100]+ec,phase=-b*np.unwrap(np.angle(q)),grad=b*grad)
 os.replace(str(dest)+'.tmp.npz',dest)
 print(tag,'centroid',flush=True)
for p in sys.argv[1:]:
 for line in Path(p).read_text().splitlines():measure(line)
