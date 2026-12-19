import numpy as np,sys,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from scipy.interpolate import CubicSpline
def prepare(f,mode,e):
 d=np.load(('alt' if mode=='equil' else '')+f+'.npz')
 scale=1+e
 r=np.arange(1601)*.25
 idx=np.arange(25);x,y=np.indices((5,5));opp=(5*((-x)%5)+(-y)%5).ravel()
 l=np.searchsorted(idx[idx<=opp],np.minimum(idx,opp))
 raw=d['A']
 a=np.zeros((1601,9,13))
 for j in range(9):
  s=1 if not j else scale
  a[:,j]=CubicSpline(np.arange(20001)*.02,raw[:,j])(np.minimum(r/s,400))/s**1.5
 if e<0:a[r>=400*scale,1:]=0
 X=np.zeros((4,1601,25,5));X[0]+=a[:,0,l,None]
 for j in range(1,5):
  z=2*(a[:,2*j-1,l,None]+1j*a[:,2*j,l,None])*np.exp(4j*np.pi*j*np.arange(5)/5)
  X[0]+=z.real;X[1]+=j*d['w']*z.imag
 file=f'size_{f}_{mode}_{e}.bin'
 X.transpose(0,2,3,1).copy().tofile(file)
 return file
def trial(job):
 f,mode,e,h,dt,R=job
 file=f'size_{f}_{mode}_{e}.bin'
 name=file[:-4]+f'_{h}_{dt}_{R}.npz'
 if Path(name).exists():return
 y=np.frombuffer(subprocess.check_output(['./test',file,str(h),str(dt),mode,'1',str(R),'2100']),float).reshape(-1,4,25,5)
 A=np.fft.fft(y[:,0],axis=-1)[...,2]/5
 phase=np.r_[0,np.angle((A[1:]*A[:-1].conj()).sum(1)).cumsum()]
 amp=np.linalg.norm(A,axis=1)
 np.savez_compressed(name,phase=phase,amp=amp)
 print(name,flush=True)
jobs=[(f,m,e) for f in ('mixed','pure') for m in ['native','equil'] for e in [.005,-.005]]
if __name__=='__main__':
 if len(sys.argv)>1:
  for j in jobs:prepare(*j)
 else:
  with ThreadPoolExecutor(6) as p:list(p.map(trial,[j+k for k in [(.5,.025,450)] for j in jobs]))
