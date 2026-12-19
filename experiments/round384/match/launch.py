from pathlib import Path
import numpy as np,subprocess as sp,sys,time,json,os
r=int(sys.argv[1])
for a,dt in [(a,dt) for dt in (.25,.125) for a in (1.2,1.)]:
 for target in [0,.31,.22]:
  runs=[]
  for j in range(6):
   if time.time()+40>int(os.environ['END']):sys.exit()
   if target==0:k=0
   elif j<2:k=target*(.36 if r==1 else .42)*[.94,1.09][j]
   else:
    (x,u),(y,v)=runs[-2:]
    k=y+(target-v)*(y-x)/(v-u)
   assert abs(k)<.3
   n=f't{r}_{int(a*10)}_{int(dt*1000)}_{int(target*100)}_{j}'
   args=[540,20,dt,420,1,1,0,a,a*a,.5,25,0,k,1,1,1]
   if Path(n+".json").exists():assert json.loads(Path(n+".json").read_text())["args"]==args
   else:
    with open(n+'.dat','w') as o:sp.run(['./vary',*map(str,args)],stdout=o,check=True,timeout=max(1,int(os.environ['END'])-time.time()))
   t,A,W=np.loadtxt(n+'.dat',usecols=[0,11,63]).T
   u=np.polyfit(t[210:],(W/A)[210:],1)[0]
   runs.append((k,u))
   print(n,k,u,flush=True)
   Path(n+'.json').write_text(json.dumps(dict(name=n,N=540,R=20,T=420,k=k,target=target,args=args)))
   if target==0 or abs(u-target)<.00002:break
