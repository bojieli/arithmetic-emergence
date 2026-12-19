from init import *
import subprocess,tempfile
# Execute the exact GPU-side branch of move.cu as a sequential CPU simulation.
def emulate(directory):
    s=Path('move.cu').read_text()
    s=s.replace('#include <cuda_runtime.h>',r'''
#include <cstring>
#define __constant__
#define __global__
struct dim3 {int x,y;};
dim3 blockIdx,threadIdx,blockDim;
const int cudaSuccess=0,cudaMemcpyHostToDevice=1,cudaMemcpyDeviceToHost=2;
const char *cudaGetErrorString(int x){return "allocation failure";}
int cudaMemcpyToSymbol(void*d,void*s,size_t k){memcpy(d,s,k);return 0;}
int cudaMalloc(double**a,size_t n){*a=(double*)malloc(n);return !(*a);}
int cudaMemcpy(void*d,void*s,size_t n,int){memcpy(d,s,n);return 0;}
int cudaMemcpy2D(void*d,size_t dp,void*s,size_t sp,size_t width,size_t height,int){
 for(size_t i=0;i<height;i++)memcpy((char*)d+i*dp,(char*)s+i*sp,width);
 return 0;
}
''')
    s=s.replace('step<<<dim3((n+255)/256,125),256>>>','''blockDim.x=256;
   for(blockIdx.y=0;blockIdx.y<125;blockIdx.y++)
   for(blockIdx.x=0;blockIdx.x<(n+255)/256;blockIdx.x++)
   for(threadIdx.x=0;threadIdx.x<256;threadIdx.x++)step''')
    s=s.replace('if(t==T*stride)break;', '''if(t==T*stride){fwrite(a,8,N,stdout);break;}''')
    p=Path(directory)/'emulator.cpp'
    p.write_text(s)
    exe=p.with_suffix('')
    subprocess.run(['clang++','-std=c++17','-O2',str(p),'-o',str(exe)],check=True)
    return exe
def run(exe,law,mode,fixture):
    h=.2;dr=.7;dt=.1;T=1
    nr,nz=17,263 # both transfer tails, two clipped outer radii and over two material periods
    idx,d=data(law)
    rng=np.random.default_rng(744)
    x,p=.02*rng.normal(size=(2,125,nr,nz))
    if fixture:
        # profiles common to all labels, isolate radial polynomial
        x[:]=np.arange(nr)[:,None]**fixture*.0001
        p[:]=0
        dt=1.
    def stream():
        yield np.array([nr,nz,len(d),int(law=='linear')],dtype='i').tobytes()
        yield idx.tobytes()
        yield d.T.tobytes()
        for q in range(0,125,5):
            for i in range(0,nr,12):
                for field in (x,p):
                    yield field[q:q+5,i:i+12,:].tobytes()
    out=subprocess.run([str(exe),str(h),str(dr),str(dt),str(T)],input=b''.join(stream()),capture_output=True,check=True)
    nr0,nz0,T0,skip,taps=np.frombuffer(out.stdout,'i',count=5)
    assert (nr0,nz0,T0)==(nr,nz,T)
    y=np.frombuffer(out.stdout,'d',offset=20)
    taps0=y[:2*taps*125].reshape(2,125,taps)
    U=y[2*taps*125:].reshape(125,nr,nz)
    if fixture:
        i=np.arange(nr-2)
        expect=fixture**2*(i**(fixture-2))*.0001/dr**2
        observed=2*(U[0,:-2,nz//2]-x[0,:-2,nz//2])/c**2
        print('r^',fixture,'radial max error',abs(observed-expect).max(),'at i=1',observed[1],expect[1])
        assert np.max(abs(observed-expect))<1e-12
        return
    # Separately form second derivative and (1/r) first derivative, using reflected negative indices.
    D2=np.zeros((nr,nr));D1=np.zeros_like(D2)
    for i in range(nr-2):
        for j,a,b in zip(range(-2,3),[-1,16,-30,16,-1],[1,-8,0,8,-1]):
            D2[i,abs(i+j)]+=a/(12*dr**2)
            D1[i,abs(i+j)]+=b/(12*dr)
    D2[0]*=2;D2[1:]+=D1[1:]/(dr*np.arange(1,nr)[:,None])
    M=np.zeros((125,125))
    M[np.arange(125)[:,None],idx]=[.5]+[-.125]*4
    old=p;u=x
    for it in range(round(1/dt)):
        fx=d[(np.arange(nz-1)-nz//2)%len(d)].T[:,None,:]*np.diff(u,axis=2)/h
        zz=np.pad(np.diff(fx,axis=2)/h,((0,0),(0,0),(1,1)))
        rr=D2@u
        if law=='linear':force=(M@u.reshape(125,-1)).reshape(u.shape)
        else:force=.5*(1+u)*(M@((1+u)**2).reshape(125,-1)).reshape(u.shape)
        acc=zz+c*c*rr-force
        v=2*u-old+dt*dt*acc if it else u+dt*p+.5*dt*dt*acc
        v[:,-2:]=x[:,-2:]
        v[:,:,[0,-1]]=x[:,:,[0,-1]]
        old,u=u,v
    obs=np.array([x[:,0],u[:,0]])[:,:,nz//2+skip*(np.arange(taps)-taps//2)]
    assert np.array_equal(taps0[0],obs[0])
    err=abs(U-u)
    print(law,'full-grid max error',err.max(),'axis',err[:,0].max(),'first off-axis',err[:,1].max(),'tap error',abs(obs-taps0).max())
    assert max(err.max(),abs(obs-taps0).max())<1e-12
with tempfile.TemporaryDirectory() as tmp:
    exe=emulate(tmp)
    for law in ['uniform','tour','linear']:run(exe,law,None,0)
    for m in [2,4]:run(exe,'tour',None,m)
for h in [.08,.04,.02]:
    nr,nz,ids,d,_=generate('tour','boost',h,2,240,True)
    n=nr*nz
    skip=int(np.floor(.5/h+.5))
    ntap=2*(nz//2//skip)+1
    print('h',h,'nr nz',nr,nz,'plane',n,'field count',125*n,'bytes per array',125*n*8,'pitch',8*n,'grid',((n+255)//256,125),'skip taps',skip,ntap)
    assert n+255<2**31 and max(125*nz,60*nz,125*ntap)<2**31
    assert 125*n*8<2**63
n=118
R=np.zeros((n,n));R[0,:3]=[-60,64,-4]
for i in range(1,n-2):
    for k,v,g in zip(range(-2,3),[-1,16,-30,16,-1],[1,-8,0,8,-1]):
        R[i,abs(i+k)]+=v+g/i
R=R[:-2,:-2]/12
W=np.diag(np.r_[.125,np.arange(1,n-2)])
lam,U=np.linalg.eig(R)
print('radial dimensionless min max maximag cond',lam.real.min(),lam.real.max(),np.max(abs(lam.imag)),np.linalg.cond(U))
print('nonzero radial weight defect upper triangle',[(tuple(map(int,ij)),(W@R-R.T@W)[tuple(ij)]) for ij in np.argwhere(abs(np.triu(W@R-R.T@W))>1e-13)])
for h in [.08,.04,.02]:
    print('h',h,'vacuum dt² lambda upper bound', (h/2)**2*(4*2.1025/h**2+c*c*abs(lam.real.min())/4+1))
