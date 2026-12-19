from run import *
from centroid import centroid
from pathlib import Path
name,left,right=[("common","1j","1j"),("mixed","1j","real"),("negative","-1j","-1j")][int(a0)]
extra=np.load(f"wave_{right}.npy")+np.load(f"wave_{left}.npy")*((-1)**ell).astype('f')[None,None,:,None,None,None]
extra=extra[:,:,:,:,:, [0,4,3,2,1]].copy()
extra[:,:,:,0]-=wave[::20,:100,:,None,None]
extra[:,:,0,0]+=2*Q/D
weight=np.exp(-(np.maximum(0,r[:100]-140)/10)**2)
buf=extra*weight[None,:,None,None,None,None].astype('f')
base=np.load('baseline.npz')
if int(a0)==-1:
    p0,s0,line0,sh0=solve(np.zeros_like(extra))
    np.savez('base.npz',p=p0,sh=sh0)
    sys.exit(0)
for j in range(5):
    z,s,line,sh=solve(np.roll(buf,j,axis=5))
    x,v,phi=centroid(line)
    import time
    while not Path("base.npz").exists():time.sleep(.25)
    data=np.load('base.npz')
    phase=1e6*(z-data['p'])[tw]@d/base['rate']
    net=base['baseline']+phase-(sh-data['sh'])
    shift=(phi-z)[tw]@d/base['rate']*1e6
    print('j',j,'center motion, vel',x[-1],max(abs(x)),max(abs(v)),'motion phase',shift,'phase',phase,'net',net,flush=True)
    np.savez_compressed(f'{name}_{j}.npz',z=z,s=s,sh=sh,net=net,x=x,v=v,phi=phi)
