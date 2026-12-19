import numpy as np,subprocess as sp,sys,json
from pathlib import Path
r=int(sys.argv[1])
def run(a,k,c,name):
 args=[540,20,.25,420,1,1,0,a,a*a,.5,25,0,k,1,c]
 with open(name+'.tmp','w') as o:sp.run(['./intervene',*map(str,args)],stdout=o,check=True,timeout=800)
 d=np.loadtxt(name+'.tmp')
 assert d.shape==(421,82) and np.isfinite(d).all()
 x=d[:,60]/d[:,31]
 u=np.polyfit(d[210:,0],x[210:],1)[0]
 print(name,k,u,'Bmax',max(d[:,32])/d[0,31],'core',d[-1,66]/d[0,31],flush=True)
 Path(name+'.tmp').rename(name+'.dat')
 Path(name+'.json').write_text(json.dumps(dict(name=name,args=args,u=u)))
 return u
for c,a in [(1,1.2),(1,1.),(.5,1.2)]:
 n=f'r{r}_c{int(10*c)}_a{int(a*10)}'
 run(a,0,c,n+'_rest')
 h=[]
 for j in range(6):
    if j<2:k=[.115,.15][r-1]*[1,.94][j]
    else:
        (x,u),(y,v)=h[-2:]
        if abs(v-u)<1e-7:break
        k=y+(.31-v)*(y-x)/(v-u)
    if not .04<k<.24:break
    u=run(a,k,c,n+f'_{j}')
    h.append((k,u))
    if abs(u-.31)<.00002:break
