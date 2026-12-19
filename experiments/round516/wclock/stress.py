import numpy as np,subprocess as sp,sys,os
from concurrent.futures import ThreadPoolExecutor
def go(params):
 fam,h,dt,eps,l,H,mode=params
 name=f'{mode}_{fam}_{h}_{dt}_{eps}_{l}_{H}'
 y=np.frombuffer(sp.check_output(['./clock',fam+'.bin',str(h),str(dt),mode,str(eps),str(l),str(H)]),float).reshape(-1,4,5,25,5)
 assert y.shape[0]==1501 and np.isfinite(y).all()
 Z=np.fft.fft(y[:,:3],axis=-1)[...,2]/5
 ref=Z[0,0].mean(0)
 z=Z@ref.conj()
 T=np.arange(len(y))*.2
 t=T[:,None,None,None]
 target=t*y[:,0]+.5*t*t*y[:,1]
 err=np.linalg.norm((target-y[:,2]).reshape(len(y),-1),axis=1)
 nr=np.linalg.norm(target.reshape(len(y),-1),axis=1)
 dev=np.sqrt(np.mean(np.abs(Z[:,0]-Z[:,0].mean(1,keepdims=True))**2,axis=(1,2)))
 np.savez_compressed(name+'.npz',t=T,z=z,err=err,nr=nr,dev=dev)
 print(name,flush=True)

for mode,amps in [('pde',[.01,.1]),('bare',[.001])]:
 jobs=[(fam,1,.025,eps,1,0,mode) for fam in ['mixed','pure','weak'] for eps in amps]
 with ThreadPoolExecutor(6) as pool:list(pool.map(go,jobs))
