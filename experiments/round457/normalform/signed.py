from pathlib import Path
import numpy as np,subprocess
from concurrent.futures import ThreadPoolExecutor
raw=Path('rad.cpp').read_text().replace('int mode=atoi(argv[3]);','double mode=1-atof(argv[3]);').replace('.5*(g[j]+c[j])','g[j]+.5*mode*(c[j]-g[j])')
Path('signed.cpp').write_text(raw)
subprocess.run('g++ -O3 -march=native -ffast-math signed.cpp -o signed',shell=True,check=True)
def task(job):
    profile,lam=job
    h,dt=1,.1
    d=np.load('sol'+profile+'.npz')
    r=np.arange(round(1600/h)+2)*h
    Y=np.array([np.interp(r,d['r'],v-1) for v in d['Y']])*np.minimum(1,300/np.maximum(r,1))
    u=np.array([np.interp(r,d['r'],v) for v in d['u']])
    angle=np.arange(5)*4*np.pi/5
    q=Y.T[:,:,None]+2**.5*u.T[:,:,None]*np.cos(angle)
    p=2**.5*d['w']*u.T[:,:,None]*np.sin(angle)
    name=f"s{profile}_{lam}"
    with open(name+'.bin','wb') as f:
        for a in [d['w'],d['E'],q,p]:a.tofile(f)
    out=np.loadtxt(subprocess.check_output(['./signed',str(h),str(dt),str(lam),name+'.bin']).splitlines())
    np.savez_compressed(name+'.npz',t=out[:,0],Q=out[:,1],I=out[:,2])
    print(name,np.ptp(out[:,1]),np.ptp(out[:,2]),flush=True)
with ThreadPoolExecutor(4) as pool:list(pool.map(task,[(p,l) for p in ['1.0','1.2'] for l in [.05,-.05,.25,-.25,1,-1]]))
