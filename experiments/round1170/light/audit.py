"""Validate both sensor and E100 reductions against raw records before archiving."""
import numpy as np
from pathlib import Path
import hashlib
for tag,n in [("rest",0),("axial",5)]:
    path=Path(f'{tag}.bin')
    if not Path(f'compact/{tag}.npz').exists():continue
    d=np.load(f'compact/{tag}.npz')
    modes=np.load(f'compact/{tag}-modes.npz')
    raw=np.memmap(path,dtype='d',mode='r')
    assert len(raw)==1+81*209*937+8001*625*10 and d['total']==raw[0]
    x=raw[1+81*209*937:].reshape(8001,625,10)
    e=raw[1:1+81*209*937].reshape(81,209,937)
    assert np.array_equal(modes['nominal'][:,:5],d['nominal'])
    t=np.arange(8001);pos=t*(n*13)/100
    j=312+pos-np.floor(pos+.5)
    idx=np.floor(j).astype(int)-3
    u=j-idx
    z=np.stack([x[t,idx+k] for k in range(8)],axis=1)
    for k in range(1,8):
        h=u[:,None,None]-np.arange(8-k)[None,:,None]
        z=((k-h)*z[:,:-1]+h*z[:,1:])/k
    err=abs(z[:,0]-modes['nominal']).max()
    print(tag,'sensor interpolation max error',err)
    assert err<1e-13
    R,Z=np.mgrid[:209,-468:469]
    ring=np.maximum(0,np.minimum((R+.5)**2,16900-Z**2)-np.maximum(0,R-.5)**2)
    E=(10/13)**3*np.pi*np.einsum('ijk,jk->i',e,ring)
    err=max(abs(E-d['energies'][:,1]))
    print(tag,'E100 max error',err)
    assert err<1e-10
    print(tag,'raw sha256',hashlib.file_digest(path.open('rb'),'sha256').hexdigest() if hasattr(hashlib,'file_digest') else hashlib.sha256(path.read_bytes()).hexdigest())
    from energy import energy
    v=float(d['params'][3])
    r=energy(v,h=10/13,width=70,harmonic=1)
    print(tag,'relative launch energy error',d['total']/r-1)
    assert abs(d['total']/r-1)<1e-10
    mass=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
    val=.009208151015845567*.5*np.exp(-50/4900)
    expected=np.zeros(10);expected[0]=val;expected[3]=-mass*val/np.sqrt(1-v*v)
    err=max(abs(modes['nominal'][0]-expected))
    print(tag,'initial ten-channel error',err)
    assert err<1e-13
