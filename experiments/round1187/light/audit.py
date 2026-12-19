"""Validate both sensor and E100 reductions against raw records before archiving."""
import numpy as np
from pathlib import Path
import hashlib
for tag,n in [("rest",0),("axial",3)]:
    path=Path(f'{tag}.bin')
    if not Path(f'compact/{tag}.npz').exists():continue
    d=np.load(f'compact/{tag}.npz')
    modes=np.load(f'compact/{tag}-modes.npz')
    raw=np.memmap(path,dtype='d',mode='r')
    assert len(raw)==1+81*241*1081+8001*721*10 and d['total']==raw[0]
    x=raw[1+81*241*1081:].reshape(8001,721,10)
    e=raw[1:1+81*241*1081].reshape(81,241,1081)
    assert np.array_equal(modes['nominal'][:,:5],d['nominal'])
    t=np.arange(8001);pos=t*1.5/np.sqrt(5)
    j=360+pos-np.floor(pos+.5)
    idx=np.floor(j).astype(int)-3
    u=j-idx
    z=np.stack([x[t,idx+k] for k in range(8)],axis=1)
    for k in range(1,8):
        h=u[:,None,None]-np.arange(8-k)[None,:,None]
        z=((k-h)*z[:,:-1]+h*z[:,1:])/k
    err=abs(z[:,0]-modes['nominal']).max()
    print(tag,'sensor interpolation max error',err)
    assert err<1e-13
    R,Z=np.mgrid[:241,-540:541]
    ring=np.maximum(0,np.minimum((R+.5)**2,22500-Z**2)-np.maximum(0,R-.5)**2)
    E=(2/3)**3*np.pi*np.einsum('ijk,jk->i',e,ring)
    err=max(abs(E-d['energies'][:,1]))
    print(tag,'E100 max error',err)
    assert err<1e-10
    print(tag,'raw sha256',hashlib.file_digest(path.open('rb'),'sha256').hexdigest() if hasattr(hashlib,'file_digest') else hashlib.sha256(path.read_bytes()).hexdigest())
    from energy import energy
    E=energy(.5,h=2/3,harmonic=1,amplitude=.009208151015845567*1.25**(-.25))
    assert abs(raw[0]/E-1)<1e-10
    print(tag,'launch relative error',raw[0]/E-1)
    mass=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
    z=np.arange(-360,361)*2/3
    val=.009208151015845567*1.25**(-.25)*.5*np.exp(-.5*(100+z*z)/4900+1j*.5*mass*z)
    expected=np.zeros((len(z),10));expected[:,0]=val.real;expected[:,1]=val.imag;expected[:,2]=mass*np.sqrt(1.25)*val.imag;expected[:,3]=-mass*np.sqrt(1.25)*val.real
    err=np.max(abs(x[0]-expected))
    print(tag,'initial ten-channel error',err)
    assert err<1e-13
