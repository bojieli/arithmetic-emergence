import os,sys,time,json,subprocess as sp
from pathlib import Path
import numpy as np
end=int(os.environ['END'])
c=float(sys.argv[1])
g=1-(1-c)**2
for a in [1.2,1.,.9,1.1]:
 for dt in [.25,.125]:
  for N in [700,540]:
   for r in [2,1]:
    for k in [0,[.115,.15][r-1]]:
     name=f's{r}_a{round(10*a)}_n{N}_dt{int(1000*dt)}_k{round(1000*k)}'
     args=[N,20,dt,420,1,1,0,a,a*a,.5,25,0,k,1,c,g]
     meta=Path(name+'.json')
     if meta.exists():
        assert json.loads(meta.read_text())['args']==args
        continue
     if time.time()+120>end:sys.exit()
     print('starting',name,c,g,flush=True)
     with open(name+'.tmp','w') as out:sp.run(['./sym'+str(r),*map(str,args)],stdout=out,check=True,timeout=end-time.time())
     z=np.loadtxt(name+'.tmp')
     assert z.shape==(421,82) and np.isfinite(z).all()
     u=np.polyfit(z[210:,0],z[210:,63]/z[210:,11],1)[0]
     rec=dict(args=args,E=z[0,11],u=u,core=z[-1,68]/z[0,11],peakB=max(z[:,32])/z[0,31],minS=min(z[:,75]))
     print(name,rec,flush=True)
     Path(name+'.tmp').rename(name+'.dat')
     meta.write_text(json.dumps(rec))
