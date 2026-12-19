import numpy as np
from pathlib import Path
from run import profiles
def norm(z):return np.sqrt(np.mean(abs(z)**2))
for path in sorted(Path('data').glob('w_*.npz')):
 _,p,D,j,kind,h,dt,T=path.stem.split('_')
 f=np.load(path)
 t=f['t']
 Q=profiles[p][1]
 a=np.load(f'../tide/pred_{D}_{Q:.6f}_4_2_0.05.npz')
 y=a['z'][t]
 print('case',p,D,kind,'vmax',np.max(abs(f['v'])))
 for mode in ('lab','boost','map'):
    def m(ell,N=64):return f[f'{mode}_{N}_{ell}']/f[f'{mode}_{N}_0']
    print(mode,'RMS ell=1..6',*[round(norm(m(l)),8) for l in range(1,7)])
    if kind=='uniform':continue
    for l in (2,4,6):
        true=m(l);pred=y[:,:,l//2]/y[:,:,0]
        print(mode,l,'err/P, err/M, normalized dot, angle diff',*[round(x,7) for x in [norm(pred-true)/norm(pred),norm(pred-true)/norm(true),np.vdot(pred,true).real/(np.linalg.norm(pred)*np.linalg.norm(true)),norm(m(l,32)-true)]])
