from run import *
from centroid import centroid
from pathlib import Path
extra=np.load('wave_1.0.npy')+np.load('wave_-1.0.npy')*((-1)**ell).astype('f')[None,None,:,None,None,None]
extra=extra[:,:,:,:,:, [0,4,3,2,1]].copy()
extra[:,:,:,0]-=wave[::20,:100,:,None,None]
extra[:,:,0,0]+=2*Q/D
weight=np.exp(-(np.maximum(0,r[:100]-140)/10)**2)
buf=extra*weight[None,:,None,None,None,None].astype('f')
base=np.load('baseline.npz')
for j in [int(a0)]:
    data=np.load('base.npz')
    for keep in [-1,1,3,5,7]:
        aug=buf.copy()
        for l in [1,3,5,7]:
            if l!=keep:aug[:,:,l]=0
        z,s,line,sh=solve(np.roll(aug,j,axis=5))
        x,v,phi=centroid(line)
        phase=1e6*(z-data['p'])[tw]@d/base['rate']
        net=base['baseline']+phase-(sh-data['sh'])
        np.savez_compressed(f'degree_{j}_{keep}.npz',z=z,s=s,sh=sh,net=net,x=x,v=v,phi=phi)
        print('j ell',j,keep,'phase shell net',phase,sh-data['sh'],net,'max xv',np.max(abs(x)),np.max(abs(v)),flush=True)
