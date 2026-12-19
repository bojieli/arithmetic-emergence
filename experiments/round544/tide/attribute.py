from solve import *
from pathlib import Path
for a in [1.,-1.]:
    file=Path('../../round540/tide/wide.npy') if a==1 else Path('wave_-1.0.npy')
    extra=np.load(file)[:,:,:,:,:, [0,4,3,2,1]].copy()
    extra[:,:,:,0]-=wave[::20,:100,:,None,None]
    extra[:,:,0,0]+=2*Q/D
    if a==1:
        p0,s0,sh0=solve(np.zeros_like(extra))
    weight=np.exp(-(np.maximum(0,r[:100]-140)/10)**2)
    buf=extra*weight[None,:,None,None,None,None].astype('f')
    z0=buf.mean(axis=-1,keepdims=True)
    basis=np.exp(2j*np.pi*np.arange(5)/5)
    k1=(.4*((buf@basis)[...,None]*basis.conj()).real).astype('f')
    for name,b in [('neutral',np.broadcast_to(z0.mean(axis=-2,keepdims=True),buf.shape)),('zero',np.broadcast_to(z0,buf.shape)),('one',k1+z0),('two',buf-k1)]:
        scores=[]
        for j in range(1 if name in ['neutral','zero'] else 5):
            z,s,sh=solve(np.roll(b,j,axis=5))
            base=np.load('baseline.npz')
            phase=1e6*(z-p0)[tw]@d/base['rate']
            net=base['baseline']+phase-(sh-sh0)
            print(a,name,j,'phase shell net',phase,sh-sh0,net,flush=True)
            scores.append(net)
            np.savez_compressed(f'diag_{a}_{name}_{j}.npz',z=z,s=s,sh=sh,net=net)
        print(a,name,'mean sd',np.mean(scores,axis=0),np.std(scores,axis=0),flush=True)
