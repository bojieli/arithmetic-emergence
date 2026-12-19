import numpy as np,subprocess as sp
from concurrent.futures import ThreadPoolExecutor
def run(job):
    family,h,dt,mode,H=job
    name=f'{family}_{h}_{dt}_{mode}_{H}'
    y=np.frombuffer(sp.check_output(['./sim',family+'.bin',str(h),str(dt),mode,str(H)]),float).reshape(-1,4,25,5)
    assert np.isfinite(y).all()
    Z=np.fft.fft(y,axis=3)[:,:3,:,2]/5
    ref=Z[0,0]
    phase=Z@ref.conj()
    T=np.arange(len(y))*.2
    target=T[:,None]*y[:,0].reshape(len(y),125)+T[:,None]**2/2*y[:,1].reshape(len(y),125)
    err=np.linalg.norm(target-y[:,2].reshape(len(y),125),axis=1)
    nr=np.linalg.norm(target,axis=1)
    np.savez_compressed(name+'.npz',t=T,Z=phase,z=Z[:,:,abs(ref).argmax()],err=err,nr=nr)
    print(name,flush=True)
jobs=[]
for fam in ['pure','mixed','weak']:
    for h,dt in [(1,.05),(1,.025),(.5,.025),(.5,.0125)]:
        jobs.append((fam,h,dt,'pde',0))
    for mode in ['harm','bare','tan']:
        jobs.append((fam,1,.025,mode,0))
    for H in [.001,-.001,.0005,-.0005,.00025,-.00025,.000125,-.000125]:
        jobs.append((fam,1,.025,'pde',H))
with ThreadPoolExecutor(6) as p:list(p.map(run,jobs))
