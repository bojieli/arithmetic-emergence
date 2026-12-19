import numpy as np, time,os,json,subprocess as sp,sys
from pathlib import Path
end=int(os.environ['END'])
def trial(N,k,j):
 name=f'n{N}_s{r}_a{int(10*a)}_dt{int(dt*1000)}_v{int(100*target)}_{j}'
 args=[N,20,dt,420,1,1,0,a,a*a,.5,25,0,k,1]+([1,1] if restored else [])
 meta=Path(name+'.json')
 if meta.exists():
    rec=json.loads(meta.read_text())
    assert rec['args']==args
    return rec['speed']
 if time.time()+60>end:sys.exit()
 with open(name+'.dat','w') as out:
    sp.run(['./sym'+str(r),*map(str,args)],stdout=out,timeout=end-time.time(),check=True)
 t,E,W=np.loadtxt(name+'.dat',usecols=[0,11,63]).T
 assert len(t)==421 and (E>0).all()
 u=np.polyfit(t[210:],(W/E)[210:],1)[0]
 print(name,k,u,flush=True)
 meta.write_text(json.dumps(dict(args=args,speed=u,target=target)))
 return u
restored=int(sys.argv[1])==0
for dt in [.25,.125]:
 for a in [1.2,1.,.9,1.1]:
  for r in ([2,1] if restored else [int(sys.argv[1])]):
   for target in [0,.31,.22]:
    hist=[]
    for j in range(6):
     if target==0:k=0
     elif j<2:k=target*(.36 if r==1 else .42)*[.94,1.09][j]
     else:
        (x,u),(y,v)=hist[-2:]
        if abs(v-u)<1e-8:break
        k=y+(target-v)*(y-x)/(v-u)
     if abs(k)>=.3:break
     speed=trial(700,k,j)
     hist.append((k,speed))
     if not target or abs(speed-target)<2e-5:break
    if hist:trial(540,hist[-1][0],len(hist)-1)
