import numpy as np,subprocess as sp,sys,json
from pathlib import Path
r=int(sys.argv[1])
def run(a,k,c,name):
 args=[540,20,dt,420,1,1,0,a,a*a,.5,25,0,k,1,c]
 with open(name+'.tmp','w') as o:sp.run(['./intervene',*map(str,args)],stdout=o,check=True,timeout=800)
 d=np.loadtxt(name+'.tmp')
 assert d.shape==(421,82) and np.isfinite(d).all()
 x=d[:,60]/d[:,31]
 u=np.polyfit(d[210:,0],x[210:],1)[0]
 print(name,k,u,'Bmax',max(d[:,32])/d[0,31],'core',d[-1,66]/d[0,31],flush=True)
 Path(name+'.tmp').rename(name+'.dat')
 Path(name+'.json').write_text(json.dumps(dict(name=name,args=args,u=u)))
 return u
for dt in [.125,.25]:
 for c,a in [(1,1.2),(0,1.2),(.5,1.2),(.75,1.2),(.25,1.2),(1,1.),(1,1.1),(1,.9),(.9,1.2),(.6,1.2)]:
    if dt==.25 and (c,a) in [(1,1.2),(1,1.),(.5,1.2),(0,1.2)]:continue
    run(a,0,c,f'r{r}_dt{int(dt*1000)}_c{round(100*c)}_a{round(a*100)}')
for dt in [.25,.125]:
 for a in [1.2,1.]:
    for c in [1,.75,.5,.25,0]:
        run(a,[.115,.15][r-1],c,f'm{r}_dt{int(dt*1000)}_c{round(100*c)}_a{round(a*100)}')
