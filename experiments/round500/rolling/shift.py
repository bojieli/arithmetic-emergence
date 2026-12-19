import numpy as np,cupy as cp,sys,time
from types import SimpleNamespace
a=SimpleNamespace(pin=0,freeze=0,rule='orig')
family,mode,ns,hs,ds,out=sys.argv[1:]
N=int(ns);dx=float(hs);dt=float(ds);NY=5;N3=N**3
src = r'''
#define NY %d
#define C (NY*25)
__device__ void force(const double*x,double*f,double*V){
 double b[C],v=0;
 for(int c=0;c<C;c++)b[c]=x[c]*x[c];
 for(int y=0;y<NY;y++){int yp=(y+1)%%NY,ym=(y+NY-1)%%NY;
  for(int q=0;q<5;q++)for(int z=0;z<5;z++){
   int c=(y*5+q)*5+z;
   double g=(4*b[c]-b[(y*5+(q+1)%%5)*5+z]-b[(y*5+(q+4)%%5)*5+z]-b[(yp*5+q)*5+(z+q)%%5]-b[(ym*5+q)*5+(z+5-q)%%5])/8;
   v+=b[c]*g/8;f[c]=x[c]*g/2;
  }}
 *V=v/C;
}
__device__ void flip(const double*x,double*y){
 const double T[5]={1.,0.30901699437494745,-0.8090169943749475,-0.8090169943749475,0.30901699437494745};
 for(int i=0;i<C;i+=5)for(int j=0;j<5;j++){
  double s=0;for(int k=0;k<5;k++)s+=T[(j-k+5)%%5]*x[i+k];
  y[i+j]=x[i+j]-.8*s;
 }
}
__device__ double fullforce(const double*x,double*f,int rev){
 double V;force(x,f,&V);
 if(rev){double tx[C],tf[C],V2;flip(x,tx);force(tx,tf,&V2);flip(tf,tx);
  for(int c=0;c<C;c++)f[c]=.5*(f[c]+tx[c]);V=.5*(V+V2);}
 return V;
}
__device__ double lap(const double*X,long o,long i,long j,long k,int N,double w){
 long N2=(long)N*N;
 #define AT(a,b,c) X[o+((a+N)%%N)*N2+((b+N)%%N)*N+((c+N)%%N)]
 return w*(-AT(i-2,j,k)-AT(i+2,j,k)-AT(i,j-2,k)-AT(i,j+2,k)-AT(i,j,k-2)-AT(i,j,k+2)
  +16*(AT(i-1,j,k)+AT(i+1,j,k)+AT(i,j-1,k)+AT(i,j+1,k)+AT(i,j,k-1)+AT(i,j,k+1))-90*AT(i,j,k));
}
extern "C" __global__ void kick(const double*X,double*P,int N,double dt,double w,int rev,int freeze){
 long idx=blockIdx.x*(long)blockDim.x+threadIdx.x,N3=(long)N*N*N;if(idx>=N3)return;
 long k=idx%%N,j=(idx/N)%%N,i=idx/((long)N*N);
 double x[C],f[C];
 for(int c=0;c<C;c++)x[c]=X[c*N3+idx];
 fullforce(x,f,rev);
 double mean=0;
 for(int c=0;c<C;c++){f[c]=lap(X,c*N3,i,j,k,N,w)-f[c];mean+=f[c];}
 mean=freeze?mean/C:0;
 for(int c=0;c<C;c++)P[c*N3+idx]+=dt*(f[c]-mean);
}
extern "C" __global__ void diag(const double*X,const double*P,double*O,int N,double w,int rev){
 long idx=blockIdx.x*(long)blockDim.x+threadIdx.x,N3=(long)N*N*N;if(idx>=N3)return;
 long k=idx%%N,j=(idx/N)%%N,i=idx/((long)N*N);
 const double S1[5]={0.,0.9510565162951535,0.5877852522924731,-0.5877852522924731,-0.9510565162951535};
 const double S2[5]={0.,0.5877852522924731,-0.9510565162951535,0.9510565162951535,-0.5877852522924731};
 double x[C],p[C],f[C];
 for(int c=0;c<C;c++){x[c]=X[c*N3+idx];p[c]=P[c*N3+idx];}
 double e=fullforce(x,f,rev)*C,n1=0,n2=0,r2=0,yv=0;
 for(int c=0;c<C;c++)e+=.5*p[c]*p[c]-.5*x[c]*lap(X,c*N3,i,j,k,N,w);
 for(int g=0;g<C;g+=5)for(int z=0;z<5;z++){
  double a1=0,a2=0;
  for(int q=0;q<5;q++){a1+=S1[(z-q+5)%%5]*x[g+q];a2+=S2[(z-q+5)%%5]*x[g+q];}
  a1*=.2;a2*=.4;n1+=a1*p[g+z];n2+=a2*p[g+z];r2+=a2*a2;
 }
 #if NY>1
 for(int c=0;c<25;c++){double mm=0;for(int y=0;y<NY;y++)mm+=x[y*25+c];mm/=NY;
  for(int y=0;y<NY;y++){double d=x[y*25+c]-mm;yv+=d*d;}}
 #endif
 O[idx]=e/C;O[N3+idx]=n1/C;O[2*N3+idx]=n2/C;O[3*N3+idx]=r2/C;O[4*N3+idx]=yv/C;
}
''' % NY
mod = cp.RawModule(code=src)
kick_k = mod.get_function('kick'); diag_k = mod.get_function('diag')
drift = cp.ElementwiseKernel('float64 p, float64 dt', 'float64 x', 'x += dt*p', 'drift')
blk = (256,); grd = ((N3 + 255) // 256,)
wl = 1.0 / (12 * dx * dx); rev = int(a.rule == 'rev')

def kick(X, P, h):
    kick_k(grd, blk, (X, P, np.int32(N), np.float64(h), np.float64(wl), np.int32(rev), np.int32(a.freeze)))
    if a.pin:
        P -= P.mean()

d=np.load(family+'.npz');w=float(d['w'])
prep,H=mode.split(':');H=float(H);v=0.;assert prep in ('bare','tan','shift')
g=1/np.sqrt(1-v*v) if mode=='boost' else 1.
z=(cp.arange(N)-N//2)*dx
s=(np.arange(N)-N//2)**2
u,inv=np.unique(s[:,None]+s,return_inverse=True)
ix=cp.asarray(inv.reshape(N,N))
r=cp.sqrt(cp.asarray(u[:,None])*dx**2+(g*z)**2)
assert r.max()<400
k=(r/.02).astype(cp.int32);frac=r/.02-k
cost=g*z/cp.maximum(r,1.e-12)
x,y=np.indices((5,5));idx=np.arange(25);opp=(5*((-x)%5)+(-y)%5).ravel()
lookup=np.searchsorted(idx[idx<=opp],np.minimum(idx,opp))
A,B=[cp.asarray(d[name].transpose(2,1,0).copy()) for name in ['A','B']]
X=cp.empty((125,N,N,N));P=cp.empty_like(X)
for l in range(13):
 def interp(arr,j):
  row=arr[l,j]
  return row[k]*(1-frac)+row[k+1]*frac
 for c in range(5):
  q=1+interp(A,0);b=interp(B,0);p=cp.zeros_like(q)
  for j in range(1,5):
   th=j*(4*np.pi*c/5+(-w*H*r**2/2 if prep=="shift" else 0.))
   co=2*cp.cos(th);si=2*cp.sin(th)
   re=interp(A,2*j-1);im=interp(A,2*j)
   q+=re*co-im*si
   p+=j*w*(re*si+im*co)
   b+=interp(B,2*j-1)*co-interp(B,2*j)*si
  p+=H*(q+r*b) if prep!='bare' else H
  for m in np.flatnonzero(lookup==l):
   i=(m%5*5+m//5)*5+c
   X[i]=q[ix];P[i]=p[ix]
cp.cuda.Stream.null.synchronize()
print('ready',sys.argv,flush=True)
np.savez(out+'-ic',X=X[:,N//2,N//2].get(),P=P[:,N//2,N//2].get())
t=time.time();kick(X,P,dt/2)
nt=(220 if dx==1 else 112) if not H else (200 if dx==1 else 100)
hist=cp.empty((nt+1,125,25))
for j in range(nt+1):
 hist[j]=X[:,N//2,N//2,N//2-12:N//2+13]
 if j%20==0:
  cp.cuda.Stream.null.synchronize();print(j/2,time.time()-t,flush=True)
 if j<nt:
  for _ in range(round(.5/dt)):
   drift(P,np.float64(dt),X);kick(X,P,dt)
np.save(out,hist.get())
