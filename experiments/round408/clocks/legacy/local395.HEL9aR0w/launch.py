from pathlib import Path
import numpy as np,sys,os,subprocess as sp,json,time,shutil
r=int(sys.argv[1]);src=Path(sys.argv[2]);end=int(os.environ['END'])
for a in [1.2,1.]:
 for dt in [.25,.125]:
  for n in [540,700]:
   for v in [0,.31,.22]:
    hist=[]
    for j in range(7):
        if time.time()+120>end:sys.exit()
        if not v:k=0
        elif j<2:k=v*(.37 if r==1 else .49)*[.94,1.04][j]
        else:
            (x,u),(y,w)=hist[-2:]
            if abs(w-u)<1e-8:break
            k=y+(v-w)*(y-x)/(w-u)
        if abs(k)>.25:break
        name=f'n{n}_s{r}_a{int(a*10)}_dt{int(1000*dt)}_v{round(100*v)}_{j}'
        args=[n,20,dt,420,1,1,0,a,a*a,.5,25,0,k,1]
        ref=src/(name+'.core')
        print('starting',name,k,flush=True)
        if ref.exists() and v==0:
            assert json.loads(ref.with_suffix('.json').read_text())['args']==args
            shutil.copyfile(ref,name+'.tmp')
        else:
            with open(name+'.tmp','w') as f:sp.run(['./core',*map(str,args)],stdout=f,check=True,timeout=end-time.time())
        z=np.loadtxt(name+'.tmp')
        assert z.shape==(421,122) and np.isfinite(z).all()
        speed=np.polyfit(z[210:,0],z[210:,82],1)[0]
        delta=max(abs(z[:,83]))
        hist.append((k,speed))
        Path(name+'.tmp').rename(name+'.dat')
        Path(name+'.json').write_text(json.dumps(dict(args=args,target=v,speed=speed,delta=delta)))
        print(name,'speed',speed,'delta',delta,flush=True)
        if not v or abs(speed-v)<2e-5 or delta>1e-4:break
