from concurrent.futures import ThreadPoolExecutor
import subprocess,numpy as np,sys
def trial(job):
 f,mode,R,dt=job
 h=1
 T=6500
 y=np.frombuffer(subprocess.check_output(['./speed',f+'.bin',str(h),str(dt),mode,'0',str(R),str(T)]),float).reshape(-1,4,25,5)
 z=np.fft.fft(y,axis=-1)[...,2]/5
 A,P,V,Q=z.transpose(1,0,2)
 dot=lambda a,b:(a.conj()*b).sum(1)
 norm=dot(A,A).real
 a=dot(A,V).real/norm
 freq=dot(A,P).imag/norm
 df=(dot(V,P)+dot(A,Q)).imag/norm-2*a*freq
 # discrete phase increment of exactly the same inner product as R503
 B=dot(A[:-1],A[1:])
 dB=dot(V[:-1],A[1:])+dot(A[:-1],V[1:])
 z0=np.r_[0,np.angle(B).cumsum()]
 z1=np.r_[0,(dB/B).imag.cumsum()]
 name=f'{f}_{mode}_{R}_{dt}'
 np.savez_compressed(name+'.npz',a=a,df=df,z=z0,dz=z1)
 print(name,flush=True)
if __name__=='__main__':
 jobs=[(f,m,400,.05) for f in ('mixed','pure','weak') for m in ('neutral','charged')]
 jobs+=[('mixed',m,R,dt) for m in ('neutral','charged') for R,dt in ((750,.05),(400,.025))]
 with ThreadPoolExecutor(5) as p:list(p.map(trial,jobs))
