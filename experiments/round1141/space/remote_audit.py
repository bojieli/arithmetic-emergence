import numpy as np
from pathlib import Path
from hashlib import sha256
for tag in ['rest','axial']:
    path=Path(tag+'.bin')
    x=np.memmap(path,dtype='d',mode='r')
    assert len(x)==1+81*321*1441+8001*961*10
    d=np.load('compact/'+tag+'.npz')
    q=np.load('compact/'+tag+'-modes.npz')['nominal']
    assert x[0]==d['total'] and np.array_equal(d['nominal'],q[:,:5])
    # Integer node sampling at both velocities.
    y=x[1+81*321*1441:].reshape(8001,961,10)
    print(tag,'node error',abs(q-y[:,480,:]).max())
    assert np.array_equal(q,y[:,480,:])
    e=x[1:1+81*321*1441].reshape(81,321,1441)
    R,Z=np.mgrid[:321,-720:721]*.5
    cell=np.maximum(0,np.minimum((R+.25)**2,10000-Z**2)-np.maximum(0,R-.25)**2)
    E=np.pi*.5*np.einsum('ijk,jk->i',e,cell)
    err=max(abs(E-d['energies'][:,1]))
    print(tag,'E100 max error',err)
    assert err<1e-10
    print(tag,'raw sha256',sha256(x).hexdigest())
