"""Compact envelope diagnostics from each recorded E window."""
import numpy as np
from pathlib import Path
import sys,os
for file in sys.argv[1:]:
 for line in Path(file).read_text().splitlines():
  gpu,tag,T,h,dt,v,b,linear,pad=line.split()
  T=int(T);h=float(h);dt=float(dt);v=float(v);b=int(b)
  if not Path(tag+'.bin').exists():continue
  dest=Path('compact')/(tag+'-shape.npz')
  if dest.exists():continue
  a=np.memmap(tag+'.bin',dtype=float,mode='r')
  L=round(360/h);H=1+round(160/h);N=T//100+1
  e=a[1:1+N*H*(2*L+1)].reshape(N,H,-1)
  r=h*np.arange(H)[:,None]
  z=h*np.arange(-L,L+1)[None,:]
  g=1/np.sqrt(1-v*v)
  # shape within comoving ellipsoid, no temporal correction
  weight=np.pi*h*np.maximum(0,np.minimum((r+.5*h)**2,150**2-(z*g)**2)-np.maximum(r-.5*h,0)**2)
  w=e*weight
  def mean(ob):return np.sum(w*ob,axis=(1,2))/np.sum(w,axis=(1,2))
  qr=mean(.5*r*r)
  qz=(mean(z*z)-mean(z)**2)*g*g
  np.savez(str(dest)+'.tmp',qr=qr,qz=qz)
  os.replace(str(dest)+'.tmp.npz',dest)
  print(tag,'shape',flush=True)
