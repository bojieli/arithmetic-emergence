import numpy as np
from pathlib import Path
from run import profiles
def norm(x):return np.sqrt(np.mean(abs(x)**2))
print('Q D mode ell RMS_obs RMS_pred rel_err_norm_pred correlation')
for path in sorted(Path('data').glob('w_*reverse*.npz')):
 _,p,D,j,kind,h,dt,T=path.stem.split('_')
 f=np.load(path)
 t=f['t']
 z=np.load(f'../tide/boost_{p}_{D}_9.npz')
 assert np.array_equal(z['t'],t)
 q=np.load(f'../tide/pred_{D}_{profiles[p][1]:.6f}_6_2_0.05.npz')
 for mode in ('lab','boost','map'):
    for ell in [1,2,3,4]:
        m=f[f'{mode}_64_{ell}']/f[f'{mode}_64_0']
        if mode in ('lab','boost'):
            pred=z[f'{mode}_{ell}']/z[f'{mode}_0']
        else:
            if ell==1:continue
            assert int(q['ell'][ell-1])==ell
            pred=(-1)**ell*q['z'][t,:,ell-1]/q['z'][t,:,0]
        print(p,D,mode,ell,*np.round([norm(m),norm(pred),norm(m-pred)/norm(pred),np.vdot(m,pred).real/(np.linalg.norm(m)*np.linalg.norm(pred))],7))
