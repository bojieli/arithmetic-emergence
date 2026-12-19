import json,numpy as np,sys,time,os,subprocess as sp
from pathlib import Path
r=int(sys.argv[1])
for dt in [.25,.125]:
 for n in [540,700,600]:
    for v in [0,31]:
        src=next(Path('.').glob(f'n540_s{r}_a12_dt250_v{v}_*.json'))
        args=json.loads(src.read_text())['args']
        args[0]=n;args[2]=dt
        name=f'h{n}_s{r}_a12_dt{int(dt*1000)}_v{v}_0'
        print('starting',name,flush=True)
        with open(name+'.tmp','w') as out:sp.run(['./refine',*map(str,args)],stdout=out,check=True,timeout=1500)
        z=np.loadtxt(name+'.tmp')
        assert z.shape==(421,82) and np.isfinite(z).all()
        if n==540 and dt==.25:
            ref=np.loadtxt(src.with_suffix('.dat'))
            print('replay',abs(z-ref).max(),flush=True)
            np.testing.assert_allclose(z,ref,atol=1e-8,rtol=1e-7)
        print('physical E0',z[0,11]*(540/n)**3,'speed',np.polyfit(z[210:,0],z[210:,63]/z[210:,11],1)[0],flush=True)
        Path(name+'.tmp').rename(name+'.dat')
        Path(name+'.json').write_text(json.dumps(dict(args=args,h=540/n)))
