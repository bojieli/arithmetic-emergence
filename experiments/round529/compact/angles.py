from run import profiles
from pathlib import Path
import numpy as np
def norm(a):return np.sqrt(np.mean(abs(a)**2))
for path in sorted(Path('data').glob('w_*.npz')):
 _,p,D,j,k,h,dt,T=path.stem.split('_')
 a=np.load(path)
 t=a['t']
 print('case',p,k,j)
 y=lambda m,N:a[f'{m}_{N}_2']/a[f'{m}_{N}_0']
 if k=='uniform':
    print('floor',norm(y('lab',64)[:,:2]),norm(y('lab',64)[:,2]))
    continue
 tag=('mirror',5) if k in ('mirror','cut') else ('pred',4)
 z=np.load(f'../tide/{tag[0]}_220_{profiles[p][1]:.6f}_{tag[1]}_2_0.05.npz')['z'][t]
 pred=z[:,:,1]/z[:,:,0]
 for mode in ('lab','boost','map'):
    obs=y(mode,64)
    def metrics(q):
        x,w=obs[:,q],pred[:,q]
        return norm(x),norm(w),norm(x-w)/norm(w),np.vdot(x,w).real/np.linalg.norm(x)/np.linalg.norm(w)
    print(mode,'main',*np.round(metrics(slice(2)),7),'r60',*np.round(metrics(2),7),'num',norm(obs-y(mode,32)))
