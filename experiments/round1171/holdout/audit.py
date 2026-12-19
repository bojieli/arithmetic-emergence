from pathlib import Path
import hashlib,numpy as np
for tag,d in [('half',20),('medium',15)]:
 f=Path(tag+'.bin')
 if not f.exists():continue
 h=10/d;raw=np.memmap(f,dtype='d',mode='r')
 H=16*d+1;B=36*d;Z=24*d
 d0=np.load(f'compact/{tag}.npz');m=np.load(f'compact/{tag}-modes.npz')['nominal']
 np.testing.assert_allclose(d0['params'],[8000,h,.05,.4,1])
 E=raw[1:1+81*H*(2*B+1)].reshape(81,H,2*B+1)
 x=raw[1+E.size:].reshape(8001,2*Z+1,10)
 t=np.arange(8001);j=Z+(.4*t/h-np.floor(.4*t/h+.5))
 idx=np.floor(j).astype(int)-3;u=j-idx
 z=np.stack([x[t,idx+k] for k in range(8)],axis=1)
 for k in range(1,8):
  a=u[:,None,None]-np.arange(8-k)[None,:,None]
  z=((k-a)*z[:,:-1]+a*z[:,1:])/k
 err=max(abs(z[:,0]-m).ravel())
 assert err<1e-12
 r,w=np.mgrid[:H,-B:B+1]
 ring=np.maximum(0,np.minimum((r+.5)**2,(10*d)**2-w*w)-np.maximum(r-.5,0)**2)
 dif=max(abs(np.pi*h**3*np.einsum('ijk,jk->i',E,ring)-d0['energies'][:,1]))
 assert dif<1e-9
 digest=hashlib.sha256()
 with f.open('rb') as inp:
  for block in iter(lambda:inp.read(8<<20),b''):digest.update(block)
 print(tag,'sensor err',err,'E100 err',dif,'raw sha256',digest.hexdigest())
