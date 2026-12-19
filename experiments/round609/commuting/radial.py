import numpy as np
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
def run(job):
 name,mode,T,h,dt,R=job
 file=f'{name}_{mode}_{T}_{h}_{dt}_{R}.npz'
 if Path(file).exists():return
 y=np.frombuffer(subprocess.check_output(['./run',name+'_'+mode+'.bin',str(h),str(dt),mode,'1',str(R),str(T)]),float).reshape(-1,4,25,5)
 z=np.fft.fft(y[:,0],axis=-1)[...,2]/5
 amp=np.linalg.norm(z,axis=1)
 phase=np.r_[0,np.angle((z[1:]*z[:-1].conj()).sum(1)).cumsum()]
 proj=np.linalg.norm(z.reshape(-1,5,5).mean(1),axis=1)*np.sqrt(5)/amp
 share=(abs(z.reshape(-1,5,5))**2).sum(1)/amp[:,None]**2
 np.savez_compressed(file,amp=amp,phase=phase,proj=proj,share=share)
 print(file,amp.min()/amp[0],proj.min(),flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(6) as pool:list(pool.map(run,[(f,m,*j) for j in [(1000,1,.05,750),(6000,1,.05,400)] for m in ['mapped','uniform','solo'] for f in ['mixed','pure','weak']]))
