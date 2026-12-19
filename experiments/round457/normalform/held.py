from pathlib import Path
import numpy as np, subprocess
from concurrent.futures import ThreadPoolExecutor
def task(w):
    d=np.fromfile(f'../r458/i{w}_1.0.bin')
    x=d[2:].reshape(2,1002,5,5)
    q=np.zeros((2,1602,5,5))
    q[:,:1002]=x
    q[0,1002:]=x[0,-1]*1001/np.arange(1002,1602)[:,None,None]
    name=f'w{w}'
    np.r_[d[:2],q.ravel()].tofile(name+'.bin')
    np.savez_compressed('sol'+name+'.npz',r=np.arange(1002.),w=w,Y=x[0].mean(axis=2).T+1,u=(x[0,:,:,0]-x[0].mean(axis=2)).T/np.sqrt(2))
    out=np.loadtxt(subprocess.check_output(['./signed','1','.1','1',name+'.bin']).splitlines())
    np.savez_compressed(name+'.npz',t=out[:,0],Q=out[:,1],I=out[:,2])
with ThreadPoolExecutor(3) as pool:list(pool.map(task,[.407,.4085,.4089,.410,.412,.414]))
