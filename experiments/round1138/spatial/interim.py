from pathlib import Path
import numpy as np,sys
h=.5;H=321;B=720;N=H*(2*B+1)
r=h*np.arange(H)[:,None];z=h*np.arange(-B,B+1)[None,:]
radii=np.array([100,70,200/(1+np.sqrt(5)),10,20,30,50,120,150])
weights=np.array([np.pi*h*np.maximum(0,np.minimum((r+.5*h)**2,R**2-z*z)-np.maximum(r-.5*h,0)**2) for R in radii])
for p in Path('.').glob('*.tmp' if 'final' not in sys.argv else '*.bin'):
 n=min(81,(p.stat().st_size//8-1)//N)
 if n<1:continue
 a=np.memmap(p,dtype=float,mode='r',shape=(1+n*N,))
 e=a[1:].reshape(n,H,2*B+1)
 assert np.isfinite(e).all() and e.min()>=0
 vals=np.einsum('ijk,hjk->ih',weights,e,optimize=False)/a[0]
 print(p.stem,n,round(a[0],10),*np.round(vals[:,-1],6))
 np.savez(p.stem+'-interim.npz',radii=radii,E0=a[0],fractions=vals,peak=np.max(e,axis=(1,2)),peakr=h*(np.argmax(e.reshape(n,-1),axis=1)//(2*B+1)),peakz=h*(np.argmax(e.reshape(n,-1),axis=1)%(2*B+1)-B))
