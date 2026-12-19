from launch import *
from scipy.ndimage import map_coordinates
from pathlib import Path
for tag,path in [('reverse','emit.npy'),('mirror','emitm.npy')]:
    if not Path(path).exists():continue
    s=np.load(path,mmap_mode='r')[:,:,:,0,:]@np.exp(-4j*np.pi*np.arange(5)/5)
    data=np.load(f'../compact/data/w_b_220_0_{tag}_2_0.05_1100.npz')
    t=data['t']
    R=np.array([20,40,60])[None,:,None]
    u,wg=np.polynomial.legendre.leggauss(64)
    X=data['x'][:,None,None];V=data['v'][:,None,None]
    gamma=1/np.sqrt(1-V**2)
    Z=220+X+gamma*R*u
    T=t[:,None,None]+V*gamma*R*u
    rr=np.sqrt(Z**2+R**2*(1-u*u))
    z=Z/rr
    coords=np.array(np.broadcast_arrays(T,(rr-60)/2))
    total=sum(map_coordinates(s[:,:,l],coords,order=3)*eval_legendre(l,z) for l in range(9))
    if tag=='mirror':total+=total[:,:,::-1].copy()
    val=np.stack([total@(wg*(l+.5)*eval_legendre(l,u)) for l in range(7)],axis=2)
    np.savez_compressed('external_'+tag+'.npz',t=t,z=val)
    name='pred_220_0.908593_4_2_0.05.npz' if tag=='reverse' else 'mirror_220_0.908593_5_2_0.05.npz'
    a=np.load(name)['z'][t]
    baseline=a[:,:,1]/a[:,:,0]
    obs=data['boost_64_2']/data['boost_64_0']
    resid=obs-baseline
    pred=(val[:,:,2]-baseline*val[:,:,0])/data['boost_64_0']
    for i in range(3):
        o=resid[:,i];q=pred[:,i]
        norm=lambda x:np.sqrt(np.mean(abs(x)**2))
        print(tag,i,'absolute W2, RMSobs, predicted, dot, rel error',norm(val[:,i,2]),norm(o),norm(q),np.vdot(o,q)/np.linalg.norm(o)/np.linalg.norm(q),norm(o-q)/norm(o))
