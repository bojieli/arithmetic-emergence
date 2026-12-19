from pathlib import Path
import numpy as np,subprocess,tempfile
s=Path('evolve.cu').read_text();baseline=Path('../../round503/late/evolve.cu').read_text()
assert baseline[baseline.index('__global__'):baseline.index('int main')] in s
s=s[s.index('__global__ void energy'):s.index('int main')]
s=s.replace('__global__ void energy','extern "C" void energy').replace(' int p=blockIdx.x*blockDim.x+threadIdx.x;',' for(int p=0;p<nn*nz;p++){').replace('return;','continue;')+'}'
import ctypes
with tempfile.TemporaryDirectory() as d:
 f=Path(d)/'diag.cpp';f.write_text(s)
 subprocess.run(['clang++','-O3','-shared','-fPIC','-o',str(f)+'.so',str(f)],check=True)
 lib=ctypes.CDLL(str(f)+'.so')
 seed=np.random.default_rng(1092)
 nr,nz=42,80
 X=seed.normal(0,.02,(5,5,5,nr,nz));V=.02*seed.normal(size=X.shape)
 for h,dt in [(1.25,.05),(1.,.05),(1.25,.025)]:
  for init in [0,1]:
   U=V if init else X-dt*V
   e=np.zeros((nr-2,nz))
   def ptr(a):return ctypes.c_void_p(a.ctypes.data)
   lib.energy(ptr(X),ptr(U),nr,nz,ctypes.c_double(1/(12*h*h)),ctypes.c_double(dt),init,ptr(e),nr-2)
   F=(1+X)**2;tx=np.roll(F,-1,axis=1)
   def along(a,d):return np.stack([np.roll(np.roll(a[:,i],-d,axis=0),-d*i,axis=1) for i in range(5)],axis=1)
   ty=along(F,1)
   G=(1+X)*(4*F-tx-ty-np.roll(F,1,axis=1)-along(F,-1))/16
   def derivatives(axis):
    def shift(k):return np.roll(X,-k,axis) if axis==-1 else X[...,np.minimum(nr-1,abs(np.arange(nr)+k)),:]
    a,b,c,d=map(shift,[-2,-1,1,2])
    return (a-d+8*(c-b))/(12*h),(-a-d+16*(b+c)-30*X)/(12*h*h)
   zr,zz=derivatives(-1);r,rr=derivatives(-2)
   rr[...,1:,:]+=r[...,1:,:]/(h*np.arange(1,nr)[:,None]);rr[...,0,:]*=2
   P=V if init else V+dt/2*(rr+zz-G)
   pred=(.5*(P**2+zr**2+r**2)+((F-tx)**2+(F-ty)**2)/64).mean(axis=(0,1,2))
   diff=np.max(abs(pred[:-2,2:-2]-e[:,2:-2]))
   print(h,dt,init,diff);assert diff<1e-15
