from pathlib import Path
import numpy as np,sys
for r,root in enumerate(sys.argv[1:],start=1):
 for u,j in [(0,0),(31,3)]:
    p=Path(root)/f't{r}_12_250_{u}_{j}.dat'
    d=np.loadtxt(p)
    a=d[:,31]/d[0,31]
    b=d[:,32]/d[0,31]
    core=d[:,66]/d[0,31]
    E=d[:,68]/d[0,11]
    print(p.name,'min core',core.min(),'fraction below .8',np.mean(core<.8),'coreE min',E.min(),'corrAB',np.corrcoef(a,b)[0,1],'stdA',a.std(),'stdA+2B',(a+2*b).std(),'driftA+2B',a[-1]+2*b[-1]-a[0]-2*b[0])
