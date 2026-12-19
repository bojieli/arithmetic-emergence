"""Validate both sensor and E100 reductions against raw records before archiving."""
import numpy as np
from pathlib import Path
import hashlib
for tag,n in [("heavy",1)]:
    path=Path(f'{tag}.bin')
    if not Path(f'compact/{tag}.npz').exists():continue
    d=np.load(f'compact/{tag}.npz')
    modes=np.load(f'compact/{tag}-modes.npz')
    raw=np.memmap(path,dtype='d',mode='r')
    assert len(raw)==1+81*241*1081+8001*721*10 and d['total']==raw[0]
    x=raw[1+81*241*1081:].reshape(8001,721,10)
    e=raw[1:1+81*241*1081].reshape(81,241,1081)
    assert np.array_equal(modes['nominal'][:,:5],d['nominal'])
    t=np.arange(8001);pos=t/np.sqrt(5.)/(2/3)
    j=360+pos-np.floor(pos+.5)
    idx=np.floor(j).astype(int)-3
    u=j-idx
    z=np.stack([x[t,idx+k] for k in range(8)],axis=1)
    for k in range(1,8):
        h=u[:,None,None]-np.arange(8-k)[None,:,None]
        z=((k-h)*z[:,:-1]+h*z[:,1:])/k
    err=abs(z[:,0]-modes['nominal']).max()
    print(tag,'sensor interpolation max error',err)
    assert err<1e-12
    R,Z=np.mgrid[:241,-540:541]
    ring=np.maximum(0,np.minimum((R+.5)**2,22500-Z**2)-np.maximum(0,R-.5)**2)
    E=(2/3)**3*np.pi*np.einsum('ijk,jk->i',e,ring)
    err=max(abs(E-d['energies'][:,1]))
    print(tag,'E100 max error',err)
    assert err<1e-10
    print(tag,'raw sha256',hashlib.file_digest(path.open('rb'),'sha256').hexdigest() if hasattr(hashlib,'file_digest') else hashlib.sha256(path.read_bytes()).hexdigest())
    shift=(np.floor(pos[::100]+.5)-pos[::100])*(2/3)
    r=R*(2/3);z=Z*(2/3)
    adjusted=[]
    for field,s in zip(e,shift):
        w=np.pi*(2/3)*np.maximum(0,np.minimum((r+1/3)**2,10000-(z+s)**2)-np.maximum(0,r-1/3)**2)
        adjusted.append(np.sum(field*w))
    np.savez('compact/heavy-corrected.npz',E100=adjusted,shift=shift)
    v=1/np.sqrt(5.)
    b=x[0]
    zz=(np.arange(721)-360)*(2/3)
    m=np.sqrt((1-np.cos(4*np.pi/5))/4)
    q=.009208151015845567/2*np.exp(-(100+1.25*zz**2)/9800+1j*(np.pi/7+m*zz/2))
    p=(-1j*m*np.sqrt(1.25)+v*zz*1.25/4900)*q
    print('launch max complex q,p',abs(q-b[:,5]-1j*b[:,6]).max(),abs(p-b[:,7]-1j*b[:,8]).max())
    assert abs(q-b[:,5]-1j*b[:,6]).max()<1.e-13
    assert abs(p-b[:,7]-1j*b[:,8]).max()<1.e-13
