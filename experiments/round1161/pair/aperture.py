from pathlib import Path
import numpy as np,sys
for arg in sys.argv[1:]:
 for line in Path(arg).read_text().splitlines():
  p,tag,T,h,dt,v,b,lin,pad=line.split()
  src=Path(tag+'.bin')
  out=Path('compact')/(tag+'-aperture.npz')
  if not src.exists() or out.exists():continue
  h=float(h);n=int(T)//100+1;H=round(160/h)+1;B=round(360/h)
  a=np.memmap(src,dtype=float,mode='r')
  E=a[1:1+H*n*(2*B+1)].reshape(n,H,2*B+1)
  r=h*np.arange(H)[:,None];z=h*np.arange(-B,B+1)[None,:]
  def energy(R):
   w=np.pi*h*np.maximum(0,np.minimum((r+.5*h)**2,R*R-z*z)-np.maximum(r-.5*h,0)**2)
   return np.sum(w*E,axis=(1,2))
  x=np.array([energy(R) for R in [100,70,200/(1+np.sqrt(5))]])
  np.testing.assert_allclose(x[0],np.load(Path('compact')/(tag+'.npz'))['energies'][:,1],rtol=1e-12)
  np.savez(out,E=x)
