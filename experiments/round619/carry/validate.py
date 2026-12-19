from pathlib import Path
import numpy as np,subprocess,tempfile
s=Path('evolve.cu').read_text()
code='''#include <cmath>
struct dim{int x,y;} blockIdx,blockDim,threadIdx;
''' +s[s.index('__constant__'):s.index('int main')].replace('__constant__','const').replace('__global__ void','extern "C" void')
import ctypes as c
with tempfile.TemporaryDirectory() as td:
 p=Path(td)
 (p/'check.cpp').write_text(code+'''extern "C" void check(double *x,double *y,int nr,int nz){
 blockDim.x=1;threadIdx.x=0;
 for(int i=0;i<125;i++)for(int j=0;j<nr*nz;j++){
 blockIdx.x=j;blockIdx.y=i;step(x,y,nr,nz,1./12,1.,false);
 }}
 ''')
 subprocess.run(['clang++','-std=c++17','-O2','-shared','-fPIC',str(p/'check.cpp'),'-o',str(p/'check.so')],check=True)
 lib=c.CDLL(str(p/'check.so'))
 lib.check.argtypes=[c.c_void_p,c.c_void_p,c.c_int,c.c_int]
 rng=np.random.default_rng(545)
 for kind in ['neutral','charged','all']:
  x=rng.normal(size=(5,5,5,10,13))
  if kind=='charged':x-=x.mean(axis=2,keepdims=True)
  if kind=='neutral':x[:]=x.mean(axis=2,keepdims=True)
  x=np.ascontiguousarray(x)
  y=np.zeros_like(x)
  lib.check(x.ctypes.data,y.ctypes.data,10,13)
  a=x*(2+x)
  lap=lambda q:(-np.roll(q,2,-1)+16*np.roll(q,1,-1)-30*q+16*np.roll(q,-1,-1)-np.roll(q,-2,-1))/12
  ext=np.concatenate([x[...,2:0:-1,:],x],axis=-2)
  radial=lap(ext.swapaxes(-1,-2)).swapaxes(-1,-2)[...,2:,:]
  radial[...,0,:]*=2
  radial[...,1:8,:]+=(ext[...,1:8,:]-8*ext[...,2:9,:]+8*ext[...,4:11,:]-ext[...,5:12,:])/(12*np.arange(1,8)[:,None])
  spatial=lap(x)+radial
  import sys
  sys.path.insert(0,'../../round600/abelian')
  from bands import make
  C=np.load('matrix.npy')
  q=np.arange(125).reshape(5,5,5).transpose(1,0,2).ravel()
  grad=(1+x)*(C@a.reshape(125,-1)).reshape(x.shape)/2
  expected=2*x+spatial-grad
  err=np.max(abs(y-expected)[...,:8,2:-2]);print(kind,err)
  assert err<1.e-12
