from pathlib import Path
import subprocess as sp,sys,json,numpy as np
r,src,ref=sys.argv[1:]
for n in [540,700]:
 d=Path(src if n==540 else ref)
 key=('n' if n==540 else 'h')+f'{n}_s{r}_a12_dt250_v0_0'
 p=d/(key+'.json')
 args=json.loads(p.read_text())['args']
 z=np.loadtxt(p.with_suffix('.core' if n==540 else '.dat'))
 # Replay the first 16 time units here. The complete 700 rest trajectory is checked separately.
 args[3]=16
 with open(key+'.check','w') as out:sp.run(['./core',*map(str,args)],stdout=out,check=True)
 a=np.loadtxt(key+'.check')
 print('replay',n,np.max(abs(a[:,:z.shape[1]]-z[:17])),flush=True)
 np.testing.assert_allclose(a[:,:z.shape[1]],z[:17],rtol=1e-8,atol=1e-9)
