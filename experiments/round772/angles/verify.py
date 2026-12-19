from score import *
from init import prepare,profile
import subprocess
from tempfile import TemporaryDirectory
s=Path('move.cu').read_text()
orig=Path('../../round759/zero/move.cu').read_text()
assert s[:s.index('#ifndef CPU\n__global__ void detect')]==orig[:orig.index('int main')]
# Replace CUDA copies and kernel launch wrappers in a temporary translation unit.
s=s.replace('#include <cuda_runtime.h>',r'''
#include <cstring>
#define __constant__
#define __global__
struct dim3 {int x,y;};
dim3 blockIdx,threadIdx,blockDim;
const int cudaSuccess=0,cudaMemcpyHostToDevice=1,cudaMemcpyDeviceToHost=2;
const char *cudaGetErrorString(int x){return "emulation failed";}
int cudaMemcpyToSymbol(void*d,void*s,size_t k){memcpy(d,s,k);return 0;}
template<class T> int cudaMalloc(T**a,size_t n){*a=(T*)malloc(n);return !(*a);}
int cudaMemcpy(void*d,void*s,size_t n,int){memcpy(d,s,n);return 0;}
int cudaMemcpy2D(void*d,size_t dp,void*s,size_t sp,size_t width,size_t height,int){
 for(size_t i=0;i<height;i++)memcpy((char*)d+i*dp,(char*)s+i*sp,width);
 return 0;
}''')
s=s.replace('step<<<dim3((n+255)/256,125),256>>>','''blockDim.x=256;for(blockIdx.y=0;blockIdx.y<125;blockIdx.y++)
for(blockIdx.x=0;blockIdx.x<(n+255)/256;blockIdx.x++)for(threadIdx.x=0;threadIdx.x<256;threadIdx.x++)step''')
s=s.replace('detect<<<ns,128>>>','''for(blockIdx.x=0;blockIdx.x<ns;blockIdx.x++)for(threadIdx.x=0;threadIdx.x<128;threadIdx.x++)detect''')
with TemporaryDirectory() as root:
    tmp=Path(root)/'audit.cpp'
    tmp.write_text(s)
    exe=tmp.with_suffix('')
    subprocess.run(['clang++','-std=c++17','-O2',str(tmp),'-o',str(exe)],check=True)
    # Synthetic data separate all 21 sites and the 125 channels
    nr,nz,idx,d,_=prepare('tour','iso',4,4,2)
    rng=np.random.default_rng(772)
    X=rng.normal(size=(2,125,nr,nz))*.001
    X[0]+=np.arange(nr)[None,:,None]*.0003+np.arange(nz)[None,None,:]*.0001
    header=[np.array([nr,nz,len(d),0],dtype='i'),idx,d.T]
    src=b''.join(a.tobytes() for a in header)
    src+=b''.join(X[:,i:i+5,j:j+12].tobytes() for i in range(0,125,5) for j in range(0,nr,12))
    def run(binary):
        v=subprocess.check_output([str(binary),'4','4','.25','2'],input=src)
        return np.frombuffer(v,offset=24,dtype='d').reshape(5,3,7,2)
    dev=run(exe);cpu=run('./move')
    print('emulated device vs CPU, max',abs(dev-cpu).max())
    assert abs(dev-cpu).max()<1e-12
    vals=[]
    for r in R:
        for q in mu:
            i=round(r*np.sqrt(1-q*q)/4)
            j=nz//2+round(r*q/4)
            a=X[0,:,i,j]
            vals.append([a.mean(),a.std()])
    print('independent detector error',abs(dev[0].reshape(-1,2)-vals).max())
    assert abs(dev[0].reshape(-1,2)-vals).max()<1e-13
for h in (.08,.04,.02):
 for dr in (1,2):
    nr,nz,*_=prepare('tour','iso',h,dr,440)
    for r in R:
      for q in mu:
        i=round(r*np.sqrt(1-q*q)/dr)
        j=round(r*q/h)
        assert abs(np.hypot(i*dr,j*h)-r)<1e-10 and abs(j*h/r-q)<1e-12
        assert i<nr-2 and abs(j)<nz//2
    assert nr*nz<2**31 and 125*nr*nz*8<2**63
    print(h,dr,nr,nz,'cells per array',125*nr*nz,'bytes both',nr*nz*2000)
Q,U=profile()
U-=U.mean((1,2),keepdims=True)
print('initial max means',abs(U.mean((1,2))).max(axis=1))
print('zero symmetry error of uniform trace',abs(read('uniform','2','2')[1]-read('uniform','2','2')[1][:,:,::-1]).max())
