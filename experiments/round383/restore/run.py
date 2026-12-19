from pathlib import Path
import json,sys,subprocess as sp,numpy as np
r=int(sys.argv[1])
for a in [1.2,1.]:
 for dt in [.25,.125]:
    for k in [0,[.115,.15][r-1]]:
        name=f'r{r}_{round(a*10)}_{int(dt*1000)}_{round(k*1000)}'
        args=[540,20,dt,420,1,1,0,a,a*a,.5,25,0,k,1,1,1]
        print(name,flush=True)
        with open(name+'.tmp','w') as o:sp.run(['./restore',*map(str,args)],stdout=o,check=True,timeout=1050)
        d=np.loadtxt(name+'.tmp')
        assert d.shape==(421,82) and np.isfinite(d).all()
        print(name,'coreE',d[-1,68]/d[0,11],'minS',d[:,75].min(),'peakB',max(d[:,32])/d[0,31],flush=True)
        Path(name+'.tmp').rename(name+'.dat')
        Path(name+'.json').write_text(json.dumps(dict(name=name,args=args)))
