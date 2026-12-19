import numpy as np,subprocess as sp,sys,os
from concurrent.futures import ThreadPoolExecutor
def go(params):
 fam,h,dt,eps,l,H=params
 name=f'{fam}_{h}_{dt}_{eps}_{l}_{H}'
 y=np.frombuffer(sp.check_output(['./clock',fam+'.bin',str(h),str(dt),'pde',str(eps),str(l),str(H)]),float).reshape(-1,4,5,25,5)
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
if __name__=='__main__':
 jobs=[]
 for fam in ['mixed','pure','weak']:
  configs={'base':[(1,.025,0,1),(1,.025,.001,1),(1,.025,.0005,1),(1,.025,.001,2)],'fine':[(1,.0125,.001,1),(.5,.025,.001,1),(.5,.0125,.001,1)],'pair':[(1,.025,.001,1)]}
  for p in configs[sys.argv[1]]:
   for H in ([1e-6,-1e-6] if sys.argv[1]=='pair' else [0]): jobs.append((fam,*p,H))
 with ThreadPoolExecutor(6) as pool:list(pool.map(go,jobs))
