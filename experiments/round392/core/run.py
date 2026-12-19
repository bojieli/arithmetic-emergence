import json,numpy as np,subprocess as sp
from pathlib import Path
for n in [540,700]:
 for r in [2,1]:
    for v in [0,31]:
        d=Path('s'+str(r))
        f=next(d.glob(f'n{n}_s{r}_a12_dt250_v{v}_*.json'))
        ref=np.loadtxt(f.with_suffix('.dat'))
        args=json.loads(f.read_text())['args']
        print(f,flush=True)
        with f.with_suffix('.tmp').open('w') as out:
            sp.run(['./core',*map(str,args)],cwd=d,stdout=out,check=True,timeout=1200)
        z=np.loadtxt(f.with_suffix('.tmp'))
        assert z.shape==(421,122) and np.isfinite(z).all()
        print('max replay diff',abs(z[:,:82]-ref).max(),'max centroid residual',abs(z[:,[83,103]]).max(0),flush=True)
        np.testing.assert_allclose(z[:,:82],ref,rtol=1e-7,atol=1e-8)
        f.with_suffix('.tmp').rename(f.with_suffix('.core'))
