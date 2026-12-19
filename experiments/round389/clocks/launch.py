import subprocess as sp,os,sys,json,time
from pathlib import Path
import numpy as np
r=int(sys.argv[1])
for a in [1.2,1.]:
 for N in [540,700]:
  for dt in [.25,.125]:
   for c in [0,1,.1,10]:
    for k in [0,[.115,.15][r-1]]:
     name=f'n{N}_a{round(a*10)}_dt{int(dt*1000)}_c{c}_k{round(k*1000)}'
     args=[N,20,dt,420,1,1,0,a,a*a,.5,25,0,k,1,c]
     end=int(os.environ['END'])
     if time.time()+150>end:sys.exit()
     print('starting',name,flush=True)
     with open(name+'.tmp','w') as out:sp.run(['./power',*map(str,args)],stdout=out,check=True,timeout=end-time.time())
     z=np.loadtxt(name+'.tmp')
     assert z.shape==(421,82) and np.isfinite(z).all()
     if (N,a,dt,c,k)==(540,1.2,.25,0,0):
        orig=np.loadtxt(sys.argv[2]+f'/n540_s{r}_a12_dt250_v0_0.dat')
        print('zero check',np.max(abs(orig-z)),flush=True)
        np.testing.assert_allclose(orig,z,atol=1e-9,rtol=1e-8)
     Path(name+'.tmp').rename(name+'.dat')
     Path(name+'.json').write_text(json.dumps(dict(args=args)))
     print(name,z[-1,68]/z[0,11],z[:,75].min(),flush=True)
