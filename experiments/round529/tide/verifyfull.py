import numpy as np
from pathlib import Path
def norm(z):return np.sqrt(np.mean(abs(z)**2))
for kind,prefix in [('mirror','full'),('cut','taper')]:
    for j in range(5):
        path=Path(f'../compact/data/w_b_220_{j if j<3 else j-5}_{kind}_2_0.05_1100.npz')
        f=Path(f'{prefix}_102_{j}.npz')
        if not (path.exists() and f.exists()):continue
        obs=np.load(path);p=np.load(f)['s'][obs['t']]
        plain=np.load('mirror_220_0.908593_5_2_0.05.npz')['z'][obs['t']]
        y=obs['boost_64_2']/obs['boost_64_0']
        a=plain[:,:,1]/plain[:,:,0]
        z=p[:,:,1]/p[:,:,0]
        print('kind j r measured plain-error full-error and overlap')
        for k in range(3):
            o=y[:,k]-a[:,k];q=z[:,k]-a[:,k]
            print(kind,j,k,norm(y[:,k]),norm(o)/norm(y[:,k]),norm(o-q)/norm(y[:,k]),np.vdot(o,q).real/np.linalg.norm(o)/np.linalg.norm(q))
