from concurrent.futures import ThreadPoolExecutor
import subprocess,numpy as np
def trial(job):
 f,mode,h,dt,R,T=job
 file=('alt' if mode=='equil' else '')+f+'.bin'
 y=np.frombuffer(subprocess.check_output(['./test',file,str(h),str(dt),mode,'1',str(R),str(T)]),float).reshape(-1,4,25,5)
 A=np.fft.fft(y[:,0],axis=-1)[...,2]/5
 phase=np.r_[0,np.angle((A[1:]*A[:-1].conj()).sum(1)).cumsum()]
 amp=np.linalg.norm(A,axis=1)
 name=f'{f}_{mode}_{h}_{dt}_{R}_{T}'
 np.savez_compressed(name+'.npz',phase=phase,amp=amp)
 print(name,amp.min()/amp[0],flush=True)
if __name__=='__main__':
 jobs=[(f,m,h,dt,R,T) for h,dt,R,T in [(1.,.05,750,1000),(.5,.025,750,1000),(1.,.05,400,6500)] for m in ['native','orig','mapped','equil'] for f in ('mixed','pure','weak')]
 with ThreadPoolExecutor(2) as p:list(p.map(trial,jobs))
