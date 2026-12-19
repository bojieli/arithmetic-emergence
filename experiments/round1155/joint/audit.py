"""Independent sensor and aperture validation. Adapted from R1135 with h=.5."""
from pathlib import Path
import numpy as np
for tag,v in [('rest',0.),('axial',.3)]:
 raw=np.memmap(tag+'.bin',dtype='<f8',mode='r')
 assert raw.nbytes==914856416
 G=np.load('compact/'+tag+'.npz')
 np.testing.assert_array_equal(G['params'],[8000,.5,.025,v,1])
 shape=(81,321,1441)
 n=int(np.prod(shape))
 e=raw[1:n+1].reshape(shape)
 q=raw[n+1:].reshape(8001,961,10)
 t=np.arange(8001)
 # Neville interpolation at rational position relative to center
 steps=np.rint(10*v).astype(int)*t
 center=(steps+2)//5
 offset=steps-5*center
 j=480+np.floor_divide(offset,5)-3
 z=q[t[:,None],j[:,None]+np.arange(8)]
 pos=(480-j)+offset/5
 for k in range(1,8):
  h=pos[:,None,None]-np.arange(8-k)[None,:,None]
  z=((k-h)*z[:,:-1]+h*z[:,1:])/k
 modes=np.load('compact/'+tag+'-modes.npz')['nominal']
 np.testing.assert_array_equal(modes[:,:5],G['nominal'])
 err=abs(z[:,0]-modes).max()
 print(tag,'max abs interpolation error',err)
 assert err<1e-13
 for i,R in enumerate([50,100,150]):
  # In cell units, resolved axial slabs and transverse annuli
  r,y=np.mgrid[:321,-720:721]
  rings=np.maximum(0,np.minimum((r+.5)**2,4*R*R-y*y)-np.maximum(0,r-.5)**2)
  E=np.pi/8*np.einsum('ijk,jk->i',e,rings)
  err=max(abs(E-G['energies'][:,i]))
  print(tag,'R',R,'max abs energy error',err)
  assert err<1e-10
