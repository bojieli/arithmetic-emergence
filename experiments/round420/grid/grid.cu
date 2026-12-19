// round420/grid : full-grid solver for the reduced 15-field sector of the round406 revised rule,
// with the number d of Laplacian axes a runtime parameter.
//
// Fields per spatial site: phi[5] = Y-1 (five real x-cell components), pr[5], pi[5] (psi = pr + i pi).
// < > = mean over the 125 cell components (x,y,z).  In the reduced sector (y uniform, z-momenta 0,+-2)
// the revised rule V_new = [V(X)+V(TX)]/2 is closed (T = +1 on z-momenta 0,2,3 and -1 on 1,4, and the
// projector (1+T)/2 removes exactly the z-momenta 1,4 that X.(M0 X^2) would generate) and reduces to
// round412/dimension/radial.py:
//   a=(Y^2+|psi|^2)/2, B=M(0), C=M(2), D=M(4), M(k)=(diag(4-2cos(2 pi k x/5))-U-U')/8
//   V = <a B a>/2 + <conj(Y psi) C (Y psi)>/2 + <conj(psi^2) D psi^2>/16
//   Y_tt   = Lap Y   - [Y Ba + Re(conj(psi) C(Y psi))]
//   psi_tt = Lap psi - [psi Ba + Y C(Y psi) + conj(psi) D(psi^2)/4]
// Charge density = (pi*pr_t - pr*pi_t)/5 ; for psi = u exp(-i w t) this is w <u^2>.
//
// modes: relax  = FIRE minimisation of E = int<|grad Y|^2+|grad u|^2>/2 + int V + J^2/(2 int<u^2>)
//        evolve = velocity Verlet on all 15 fields.
// bc:    oct = mirror at the low face of every axis + Dirichlet at the high face (exact for a centred
//              radial object, 2^d cheaper); per = periodic; box = Dirichlet everywhere.
// tail=1 (d>=3, bc=oct): the Dirichlet ghost value of phi is set to the measured monopole tail
//        -A/r^(d-2), A = int<grad^2 source>/( (d-2) S_{d-1} ), instead of 0.  Removes the O(1/L)
//        finite-box error of the massless Y field.  tail=0 keeps plain Dirichlet, for box convergence.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <cuda_runtime.h>

#ifndef REALT
#define REALT double
#endif
typedef REALT real;

#define CK(x) do{cudaError_t e_=(x); if(e_){fprintf(stderr,"CUDA error %s line %d: %s\n",#x,__LINE__,cudaGetErrorString(e_));exit(1);} }while(0)

struct Geo { int d, bc, n[4]; long str[4]; long N; double h, h2inv, org; int tail; };

__device__ __constant__ double C2d[5]={2.0,5.6180339887498949,3.3819660112501051,3.3819660112501051,5.6180339887498949};
__device__ __constant__ double C4d[5]={2.0,3.3819660112501051,5.6180339887498949,5.6180339887498949,3.3819660112501051};

__device__ __forceinline__ void neigh(const Geo g, long i, long*np, long*nm, int*co){
  for(int k=0;k<g.d;k++){
    int ck=(int)((i/g.str[k])%g.n[k]); co[k]=ck; long s=g.str[k];
    if(g.bc==0){ np[k]=(ck==g.n[k]-1)? i-s*(g.n[k]-1) : i+s; nm[k]=(ck==0)? i+s*(g.n[k]-1) : i-s; }
    else if(g.bc==1){ np[k]=(ck==g.n[k]-1)? -1 : i+s; nm[k]=(ck==0)? i+s : i-s; }
    else { np[k]=(ck==g.n[k]-1)? -1 : i+s; nm[k]=(ck==0)? -1 : i-s; }
  }
}
__device__ __forceinline__ double wtof(const Geo g,const int*co){
  if(g.bc!=1) return 1.0; double w=1.0; for(int k=0;k<g.d;k++) if(co[k]) w*=2.0; return w;
}
// order-preserving unsigned key for a double of either sign (and its inverse on the host)
__device__ __forceinline__ unsigned long long dkey(double x){
  unsigned long long b=(unsigned long long)__double_as_longlong(x);
  return (b&0x8000000000000000ull)? ~b : (b|0x8000000000000000ull); }
static inline double dunkey(unsigned long long k){
  unsigned long long b=(k&0x8000000000000000ull)? (k&0x7fffffffffffffffull) : ~k;
  double r; memcpy(&r,&b,8); return r; }
__device__ __forceinline__ double rad2(const Geo g,const int*co){
  double r2=0; for(int k=0;k<g.d;k++){ double x=(co[k]-g.org)*g.h; r2+=x*x; } return r2;
}
// ghost value of phi one cell beyond face `side` (+1 high, -1 low) of axis kk, when tail>0:
// the measured monopole tail -A/r^(d-2) of the exactly massless Y field.
__device__ __forceinline__ double ghostphi(const Geo g,const int*co,int kk,int side,double A){
  if(!g.tail) return 0.0;
  double r2=0;
  for(int k=0;k<g.d;k++){ double x=(k==kk)? ((side>0? g.n[k] : -1)-g.org)*g.h : (co[k]-g.org)*g.h;
    r2+=x*x; }
  return -A*pow(r2,-(g.d-2)*0.5);
}

// ---- local (cell-space) nonlinear force and potential ----
__device__ __forceinline__ void locf(const real*Y,const real*pr,const real*pi,
                                     real*gY,real*gr,real*gi,real*Vo){
  real a[5],G[5],Gi[5],H[5],Hi[5];
  for(int x=0;x<5;x++){ a[x]=(real)0.5*(Y[x]*Y[x]+pr[x]*pr[x]+pi[x]*pi[x]);
    G[x]=Y[x]*pr[x]; Gi[x]=Y[x]*pi[x]; H[x]=pr[x]*pr[x]-pi[x]*pi[x]; Hi[x]=(real)2*pr[x]*pi[x]; }
  real V=0;
  for(int x=0;x<5;x++){ int xp=(x+1)%5,xm=(x+4)%5;
    real Ba=(a[x]*(real)2-a[xp]-a[xm])*(real)0.125;
    real Cr=((real)C2d[x]*G[x]-G[xp]-G[xm])*(real)0.125;
    real Ci=((real)C2d[x]*Gi[x]-Gi[xp]-Gi[xm])*(real)0.125;
    real Dr=((real)C4d[x]*H[x]-H[xp]-H[xm])*(real)0.125;
    real Di=((real)C4d[x]*Hi[x]-Hi[xp]-Hi[xm])*(real)0.125;
    gY[x]=Y[x]*Ba+pr[x]*Cr+pi[x]*Ci;
    gr[x]=pr[x]*Ba+Y[x]*Cr+(real)0.25*(pr[x]*Dr+pi[x]*Di);
    gi[x]=pi[x]*Ba+Y[x]*Ci+(real)0.25*(pr[x]*Di-pi[x]*Dr);
    V += (real)0.5*a[x]*Ba+(real)0.5*(G[x]*Cr+Gi[x]*Ci)+(H[x]*Dr+Hi[x]*Di)/(real)16;
  }
  *Vo=V*(real)0.2;
}

// =================== evolve (15 components, f[c*N+i]) ===================
__global__ void k_force(const Geo g,const real*__restrict__ f,real*__restrict__ F,int noatt,double A){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=g.N) return;
  long np[4],nm[4]; int co[4]; neigh(g,i,np,nm,co);
  real v[15],lp[15];
  for(int c=0;c<15;c++){
    const real* fc=f+c*g.N; real x0=fc[i],s=0;
    for(int k=0;k<g.d;k++){
      if(np[k]>=0) s+=fc[np[k]]; else if(c<5) s+=(real)ghostphi(g,co,k,1,A);
      if(nm[k]>=0) s+=fc[nm[k]]; else if(c<5) s+=(real)ghostphi(g,co,k,-1,A);
    }
    v[c]=x0; lp[c]=(s-(real)(2*g.d)*x0)*(real)g.h2inv;
  }
  real Y[5],gY[5],gr[5],gi[5],V;
  for(int x=0;x<5;x++) Y[x]=noatt?(real)1:((real)1+v[x]);
  locf(Y,v+5,v+10,gY,gr,gi,&V);
  for(int x=0;x<5;x++){
    F[x*g.N+i]      = noatt? (real)0 : lp[x]-gY[x];
    F[(5+x)*g.N+i]  = lp[5+x]-gr[x];
    F[(10+x)*g.N+i] = lp[10+x]-gi[x];
  }
}
__global__ void k_kick(long M,real*vel,const real*F,real c){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=M) return; vel[i]+=c*F[i]; }
__global__ void k_drift(long M,real*f,const real*vel,real c){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=M) return; f[i]+=c*vel[i]; }
__global__ void k_pin(const Geo g,real*F,const double*mean){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=g.N) return;
  for(int x=0;x<5;x++) F[x*g.N+i]-=(real)mean[x]; }
__global__ void k_zerod(double*a,int n){ if(threadIdx.x<n) a[threadIdx.x]=0; }

#define NRED 19
__global__ void k_diag(const Geo g,const real*__restrict__ f,const real*__restrict__ vel,
                       double*__restrict__ out,unsigned long long*__restrict__ mx,double thr,double A){
  __shared__ double sh[256];
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x;
  double acc[NRED]; for(int q=0;q<NRED;q++) acc[q]=0;
  if(i<g.N){
    long np[4],nm[4]; int co[4]; neigh(g,i,np,nm,co);
    real v[15],lp[15],vv[15];
    for(int c=0;c<15;c++){
      const real* fc=f+c*g.N; real x0=fc[i],s=0;
      for(int k=0;k<g.d;k++){
        if(np[k]>=0) s+=fc[np[k]]; else if(c<5) s+=(real)ghostphi(g,co,k,1,A);
        if(nm[k]>=0) s+=fc[nm[k]]; else if(c<5) s+=(real)ghostphi(g,co,k,-1,A); }
      v[c]=x0; lp[c]=(s-(real)(2*g.d)*x0)*(real)g.h2inv; vv[c]=vel[c*g.N+i];
    }
    real Y[5],gY[5],gr[5],gi[5],V; for(int x=0;x<5;x++) Y[x]=(real)1+v[x];
    locf(Y,v+5,v+10,gY,gr,gi,&V);
    double w=wtof(g,co),vol=w*pow(g.h,(double)g.d);
    double ek=0,eg=0,a2=0,q=0,phm=0,src=0;
    for(int c=0;c<15;c++){ ek+=(double)vv[c]*vv[c]; eg-=(double)v[c]*lp[c]; }
    for(int x=0;x<5;x++){ a2+=(double)v[5+x]*v[5+x]+(double)v[10+x]*v[10+x];
      q+=(double)v[10+x]*vv[5+x]-(double)v[5+x]*vv[10+x]; phm+=(double)v[x]; src+=(double)gY[x]; }
    ek*=0.1; eg*=0.1; a2*=0.2; q*=0.2; phm*=0.2; src*=0.2;
    double r2=rad2(g,co);
    acc[0]=vol*(ek+eg+(double)V); acc[1]=vol*ek; acc[2]=vol*eg; acc[3]=vol*(double)V;
    acc[4]=vol*q; acc[5]=vol; acc[6]=vol*a2; acc[7]=vol*a2*a2; acc[8]=vol*q*q;
    acc[9]=vol*phm; acc[10]=vol*a2*r2; acc[11]=(a2>thr)?vol:0.0;
    acc[12]=vol*a2*(co[0]-g.org)*g.h; acc[13]=vol*a2*sqrt(r2);
    acc[14]=vol*src; acc[15]=vol*a2*a2*r2; acc[16]=vol*q*r2;
    { double x0=(co[0]-g.org)*g.h, x1=(g.d>1)?(co[1]-g.org)*g.h:0.0;
      acc[17]=vol*a2*(3*x0*x0-r2); acc[18]=vol*a2*(x0*x0-x1*x1); }
    atomicMax(mx,(unsigned long long)__double_as_longlong(a2));
    double ym=1e30,yM=-1e30; for(int x=0;x<5;x++){ ym=fmin(ym,(double)Y[x]); yM=fmax(yM,(double)Y[x]); }
    atomicMax(mx+1,dkey(-ym)); atomicMax(mx+2,dkey(yM));   // monotonic key, valid for either sign
  }
  for(int q=0;q<NRED;q++){
    sh[threadIdx.x]=acc[q]; __syncthreads();
    for(int s=blockDim.x/2;s>0;s>>=1){ if(threadIdx.x<s) sh[threadIdx.x]+=sh[threadIdx.x+s]; __syncthreads(); }
    if(threadIdx.x==0) atomicAdd(out+q,sh[0]);
    __syncthreads();
  }
}
// ---- peak tracking: locate the largest |psi|^2 and measure the object around it ----
__global__ void k_findpeak(const Geo g,const real*f,double a2max,unsigned long long*out){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=g.N) return;
  double a2=0; for(int x=0;x<5;x++){ double pr=f[(5+x)*g.N+i],pi=f[(10+x)*g.N+i]; a2+=pr*pr+pi*pi; }
  if(a2*0.2>=a2max) atomicMin(out,(unsigned long long)i);
}
#define NSP 8
__global__ void k_sphere(const Geo g,const real*__restrict__ f,const real*__restrict__ vel,
                         long ic,double Rc,double A,double*out,int nb,double dr,double*prof){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=g.N) return;
  int co[4],cc[4];
  for(int k=0;k<g.d;k++){ co[k]=(int)((i/g.str[k])%g.n[k]); cc[k]=(int)((ic/g.str[k])%g.n[k]); }
  double r2=0;
  for(int k=0;k<g.d;k++){ double dx=co[k]-cc[k];
    if(g.bc==0){ if(dx>g.n[k]*0.5) dx-=g.n[k]; if(dx<-g.n[k]*0.5) dx+=g.n[k]; }
    dx*=g.h; r2+=dx*dx; }
  double r=sqrt(r2);
  int bin=(int)(r/dr);
  if(r>Rc && bin>=nb) return;
  long np[4],nm[4]; int co2[4]; neigh(g,i,np,nm,co2);
  real v[15],lp[15],vv[15];
  for(int c=0;c<15;c++){ const real* fc=f+c*g.N; real x0=fc[i],sm=0;
    for(int k=0;k<g.d;k++){ if(np[k]>=0) sm+=fc[np[k]]; else if(c<5) sm+=(real)ghostphi(g,co2,k,1,A);
      if(nm[k]>=0) sm+=fc[nm[k]]; else if(c<5) sm+=(real)ghostphi(g,co2,k,-1,A); }
    v[c]=x0; lp[c]=(sm-(real)(2*g.d)*x0)*(real)g.h2inv; vv[c]=vel[c*g.N+i]; }
  real Y[5],gY[5],gr[5],gi[5],V; for(int x=0;x<5;x++) Y[x]=(real)1+v[x];
  locf(Y,v+5,v+10,gY,gr,gi,&V);
  double vol=wtof(g,co2)*pow(g.h,(double)g.d),ek=0,eg=0,a2=0,q=0,ph=0;
  for(int c=0;c<15;c++){ ek+=(double)vv[c]*vv[c]; eg-=(double)v[c]*lp[c]; }
  for(int x=0;x<5;x++){ a2+=(double)v[5+x]*v[5+x]+(double)v[10+x]*v[10+x];
    q+=(double)v[10+x]*vv[5+x]-(double)v[5+x]*vv[10+x]; ph+=(double)v[x]; }
  ek*=0.1; eg*=0.1; a2*=0.2; q*=0.2; ph*=0.2;
  if(r<=Rc){
    atomicAdd(out+0,vol); atomicAdd(out+1,vol*q); atomicAdd(out+2,vol*(ek+eg+(double)V));
    atomicAdd(out+3,vol*a2); atomicAdd(out+4,vol*a2*r2); atomicAdd(out+5,vol*(double)V);
    atomicAdd(out+6,vol*ek); atomicAdd(out+7,vol*eg);
  }
  if(bin<nb){ atomicAdd(prof+bin,vol); atomicAdd(prof+nb+bin,vol*a2);
              atomicAdd(prof+2*nb+bin,vol*ph); atomicAdd(prof+3*nb+bin,vol*q); }
}
__global__ void k_forcemean(const Geo g,const real*F,double*out){
  __shared__ double sh[256];
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x;
  for(int x=0;x<5;x++){
    double a=0;
    if(i<g.N){ int co[4]; for(int k=0;k<g.d;k++) co[k]=(int)((i/g.str[k])%g.n[k]); a=wtof(g,co)*(double)F[x*g.N+i]; }
    sh[threadIdx.x]=a; __syncthreads();
    for(int s=blockDim.x/2;s>0;s>>=1){ if(threadIdx.x<s) sh[threadIdx.x]+=sh[threadIdx.x+s]; __syncthreads(); }
    if(threadIdx.x==0) atomicAdd(out+x,sh[0]);
    __syncthreads();
  }
}

// =================== relax (10 components: phi[5], u[5]) ===================
__global__ void k_rgrad(const Geo g,const real*__restrict__ f,real*__restrict__ G,real om2,double A){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=g.N) return;
  long np[4],nm[4]; int co[4]; neigh(g,i,np,nm,co);
  real v[10],lp[10];
  for(int c=0;c<10;c++){
    const real* fc=f+c*g.N; real x0=fc[i],s=0;
    for(int k=0;k<g.d;k++){
      if(np[k]>=0) s+=fc[np[k]]; else if(c<5) s+=(real)ghostphi(g,co,k,1,A);
      if(nm[k]>=0) s+=fc[nm[k]]; else if(c<5) s+=(real)ghostphi(g,co,k,-1,A); }
    v[c]=x0; lp[c]=(s-(real)(2*g.d)*x0)*(real)g.h2inv;
  }
  real Y[5],z[5]={0,0,0,0,0},gY[5],gr[5],gi[5],V;
  for(int x=0;x<5;x++) Y[x]=(real)1+v[x];
  locf(Y,v+5,z,gY,gr,gi,&V);
  for(int x=0;x<5;x++){ G[x*g.N+i]=-lp[x]+gY[x]; G[(5+x)*g.N+i]=-lp[5+x]+gr[x]-om2*v[5+x]; }
}
#define NRR 10
__global__ void k_rdiag(const Geo g,const real*__restrict__ f,double*__restrict__ out,
                        unsigned long long*mx,double A){
  __shared__ double sh[256];
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x;
  double acc[NRR]; for(int q=0;q<NRR;q++) acc[q]=0;
  if(i<g.N){
    long np[4],nm[4]; int co[4]; neigh(g,i,np,nm,co);
    real v[10],lp[10];
    for(int c=0;c<10;c++){
      const real* fc=f+c*g.N; real x0=fc[i],s=0;
      for(int k=0;k<g.d;k++){
        if(np[k]>=0) s+=fc[np[k]]; else if(c<5) s+=(real)ghostphi(g,co,k,1,A);
        if(nm[k]>=0) s+=fc[nm[k]]; else if(c<5) s+=(real)ghostphi(g,co,k,-1,A); }
      v[c]=x0; lp[c]=(s-(real)(2*g.d)*x0)*(real)g.h2inv;
    }
    real Y[5],z[5]={0,0,0,0,0},gY[5],gr[5],gi[5],V; for(int x=0;x<5;x++) Y[x]=(real)1+v[x];
    locf(Y,v+5,z,gY,gr,gi,&V);
    double w=wtof(g,co),vol=w*pow(g.h,(double)g.d),eg=0,u2=0,src=0;
    for(int c=0;c<10;c++) eg-=(double)v[c]*lp[c];
    for(int x=0;x<5;x++){ u2+=(double)v[5+x]*v[5+x]; src+=(double)gY[x]; }
    eg*=0.1; u2*=0.2; src*=0.2;
    double r2=rad2(g,co);
    acc[0]=vol*(eg+(double)V); acc[1]=vol*u2; acc[2]=vol; acc[3]=vol*u2*r2;
    acc[4]=vol*(double)V; acc[5]=vol*eg; acc[6]=vol*u2*sqrt(r2); acc[7]=vol*u2*r2*r2;
    acc[8]=vol*src; acc[9]=(i==0)?0.2*((double)v[0]+v[1]+v[2]+v[3]+v[4]):0.0;
    atomicMax(mx,(unsigned long long)__double_as_longlong(u2));
  }
  for(int q=0;q<NRR;q++){
    sh[threadIdx.x]=acc[q]; __syncthreads();
    for(int s=blockDim.x/2;s>0;s>>=1){ if(threadIdx.x<s) sh[threadIdx.x]+=sh[threadIdx.x+s]; __syncthreads(); }
    if(threadIdx.x==0) atomicAdd(out+q,sh[0]);
    __syncthreads();
  }
}
__global__ void k_dots(long M,const real*G,const real*vel,double*out){
  __shared__ double sh[256];
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x;
  double a[3]={0,0,0};
  if(i<M){ double gg=G[i],vv=vel[i]; a[0]=-gg*vv; a[1]=gg*gg; a[2]=vv*vv; }
  for(int q=0;q<3;q++){
    sh[threadIdx.x]=a[q]; __syncthreads();
    for(int s=blockDim.x/2;s>0;s>>=1){ if(threadIdx.x<s) sh[threadIdx.x]+=sh[threadIdx.x+s]; __syncthreads(); }
    if(threadIdx.x==0) atomicAdd(out+q,sh[0]);
    __syncthreads();
  }
}
__global__ void k_gmax(const Geo g,int nc,const real*G,unsigned long long*mx){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=g.N) return;
  for(int k=0;k<g.d;k++) if((int)((i/g.str[k])%g.n[k])==g.n[k]-1) return;   // skip the outer shell
  double a=0; for(int c=0;c<nc;c++) a=fmax(a,fabs((double)G[c*g.N+i]));
  atomicMax(mx,(unsigned long long)__double_as_longlong(a)); }
__global__ void k_fire(long M,real*f,real*vel,const real*G,double dt,double alpha,double scal){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=M) return;
  double v=vel[i],gg=-(double)G[i];
  v=(1.0-alpha)*v+alpha*gg*scal; v+=dt*gg;
  f[i]+=(real)(dt*v); vel[i]=(real)v; }

// =================== initial conditions ===================
__global__ void k_init_radial(const Geo g,real*f,real*vel,const double*tab,int nr,double r0,double hr,
                              double om,const double*cen,const double*velo,double phase,int nl,
                              int pertl,double perteps,unsigned int seed,double ybg){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=g.N) return;
  int co[4]; for(int k=0;k<g.d;k++) co[k]=(int)((i/g.str[k])%g.n[k]);
  double Ys[5]={0,0,0,0,0},pr[5]={0,0,0,0,0},pi[5]={0,0,0,0,0},dr[5]={0,0,0,0,0},di[5]={0,0,0,0,0};
  for(int L=0;L<nl;L++){
    double x[4],r2=0;
    for(int k=0;k<g.d;k++){ double p=(co[k]-g.org)*g.h-cen[4*L+k];
      if(g.bc==0){ double box=g.n[k]*g.h; while(p>box*0.5) p-=box; while(p<-box*0.5) p+=box; }
      x[k]=p; r2+=p*p; }
    double r=sqrt(r2);
    if(r>=r0+(nr-1)*hr) continue;
    double amp=1.0;
    if(pertl==1) amp=1.0+perteps*(r>1e-9? x[0]/r:0.0);
    else if(pertl==2) amp=1.0+perteps*(r2>1e-18? (3*x[0]*x[0]-r2)/r2:0.0);
    else if(pertl==3) amp=1.0+perteps*(r2>1e-18? (x[0]*x[0]-x[1]*x[1])/r2:0.0);
    else if(pertl==4){ unsigned int s=seed^(unsigned int)(i*2654435761u); s^=s<<13;s^=s>>17;s^=s<<5;
                       amp=1.0+perteps*((double)(s&0xffffffu)/16777215.0*2.0-1.0); }
    double t=(r-r0)/hr; int j=(int)floor(t); double w1=t-j;
    if(j<0){ j=0; w1=0; } if(j>=nr-1){ j=nr-2; w1=1; }
    double cp=cos(phase*L), sp=sin(phase*L);
    double vg=0; for(int k=0;k<g.d;k++) vg+=velo[4*L+k]*(r>1e-9? x[k]/r:0.0);
    for(int c=0;c<5;c++){
      double Yv=tab[j*10+c]*(1-w1)+tab[(j+1)*10+c]*w1;
      double uv=(tab[j*10+5+c]*(1-w1)+tab[(j+1)*10+5+c]*w1)*amp;
      double du=(tab[(j+1)*10+5+c]-tab[j*10+5+c])/hr*amp;
      Ys[c]+=Yv-1.0; pr[c]+=uv*cp; pi[c]+=uv*sp;
      dr[c]+= om*uv*sp - vg*du*cp;      // d/dt of pr = om*pi - v.grad pr
      di[c]+=-om*uv*cp - vg*du*sp;      // d/dt of pi = -om*pr - v.grad pi
    }
  }
  for(int x=0;x<5;x++){
    f[x*g.N+i]=(real)(Ys[x]+ybg-1.0); f[(5+x)*g.N+i]=(real)pr[x]; f[(10+x)*g.N+i]=(real)pi[x];
    vel[x*g.N+i]=0; vel[(5+x)*g.N+i]=(real)dr[x]; vel[(10+x)*g.N+i]=(real)di[x];
  }
}
__global__ void k_init_rel(const Geo g,real*f,const double*tab,int nr,double r0,double hr){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=g.N) return;
  double r2=0;
  for(int k=0;k<g.d;k++){ double x=((int)((i/g.str[k])%g.n[k])-g.org)*g.h; r2+=x*x; }
  double r=sqrt(r2);
  if(r>=r0+(nr-1)*hr){ for(int c=0;c<10;c++) f[c*g.N+i]=0; return; }
  double t=(r-r0)/hr; int j=(int)floor(t); double w1=t-j;
  if(j<0){ j=0; w1=0; } if(j>=nr-1){ j=nr-2; w1=1; }
  for(int c=0;c<5;c++){
    f[c*g.N+i]=(real)(tab[j*10+c]*(1-w1)+tab[(j+1)*10+c]*w1-1.0);
    f[(5+c)*g.N+i]=(real)(tab[j*10+5+c]*(1-w1)+tab[(j+1)*10+5+c]*w1);
  }
}
static int readtab(const char*fn,double*tb,int maxr,double*r0,double*hr){
  FILE*fp=fopen(fn,"r"); if(!fp) return 0; int nr=0; double a=0,b=0;
  while(nr<maxr){ double row[11]; int ok=1;
    for(int c=0;c<11;c++) if(fscanf(fp,"%lf",&row[c])!=1){ok=0;break;}
    if(!ok) break; if(nr==0) a=row[0]; if(nr==1) b=row[0];
    for(int c=0;c<10;c++) tb[nr*10+c]=row[c+1]; nr++; }
  fclose(fp); *r0=a; *hr=b-a; return nr;
}
__device__ __forceinline__ unsigned int hashu(unsigned int a){
  a^=a>>16; a*=0x7feb352du; a^=a>>15; a*=0x846ca68bu; a^=a>>16; return a; }
__global__ void k_noise(const Geo g,real*f,unsigned int seed){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=g.N) return;
  unsigned int s1=hashu((unsigned int)i*2u+seed*7919u), s2=hashu((unsigned int)i*2u+1u+seed*7919u);
  double u1=((double)(s1&0xffffffu)+0.5)/16777216.0, u2=((double)(s2&0xffffffu)+0.5)/16777216.0;
  double rr=sqrt(-2.0*log(u1));
  f[i]=(real)(rr*cos(6.283185307179586*u2));
  f[g.N+i]=(real)(rr*sin(6.283185307179586*u2));
}
__global__ void k_smooth(const Geo g,const real*a,real*b,int nc,double al){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=g.N) return;
  long np[4],nm[4]; int co[4]; neigh(g,i,np,nm,co);
  for(int c=0;c<nc;c++){ const real*ac=a+c*g.N; real x0=ac[i],s=0;
    for(int k=0;k<g.d;k++){ s+=(np[k]>=0?ac[np[k]]:x0); s+=(nm[k]>=0?ac[nm[k]]:x0); }
    b[c*g.N+i]=x0+(real)al*(s-(real)(2*g.d)*x0); }
}
__global__ void k_nsum(const Geo g,const real*nz,double*out){
  __shared__ double sh[256];
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x;
  double a[2]={0,0};
  if(i<g.N){ int co[4]; for(int k=0;k<g.d;k++) co[k]=(int)((i/g.str[k])%g.n[k]);
    double w=wtof(g,co); a[0]=w*((double)nz[i]*nz[i]+(double)nz[g.N+i]*nz[g.N+i]); a[1]=w; }
  for(int q=0;q<2;q++){
    sh[threadIdx.x]=a[q]; __syncthreads();
    for(int s=blockDim.x/2;s>0;s>>=1){ if(threadIdx.x<s) sh[threadIdx.x]+=sh[threadIdx.x+s]; __syncthreads(); }
    if(threadIdx.x==0) atomicAdd(out+q,sh[0]); __syncthreads();
  }
}
__global__ void k_mkpsi(const Geo g,const real*nz,real*f,real*vel,double scale,double om,const double*vecc){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=g.N) return;
  double a=scale*(double)nz[i], b=scale*(double)nz[g.N+i];
  for(int x=0;x<5;x++){
    double pr=a*vecc[x], pi=b*vecc[x];
    f[x*g.N+i]=0; f[(5+x)*g.N+i]=(real)pr; f[(10+x)*g.N+i]=(real)pi;
    vel[x*g.N+i]=0; vel[(5+x)*g.N+i]=(real)( om*pi); vel[(10+x)*g.N+i]=(real)(-om*pr);
  }
}
__global__ void k_coarse(const Geo g,const real*f,const real*vel,float*out,int cg,long NC){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=g.N) return;
  int co[4]; for(int k=0;k<g.d;k++) co[k]=(int)((i/g.str[k])%g.n[k]);
  long ci=0,st=1;
  for(int k=g.d-1;k>=0;k--){ ci+=(long)(co[k]/cg)*st; st*=(g.n[k]+cg-1)/cg; }
  double a2=0,q=0;
  for(int x=0;x<5;x++){ double pr=f[(5+x)*g.N+i],pi=f[(10+x)*g.N+i];
    a2+=pr*pr+pi*pi; q+=pi*(double)vel[(5+x)*g.N+i]-pr*(double)vel[(10+x)*g.N+i]; }
  atomicAdd(out+ci,(float)(a2*0.2)); atomicAdd(out+NC+ci,(float)(q*0.2));
  atomicAdd(out+2*NC+ci,(float)((double)f[i]));
}

// =================== host ===================
static const double MGAP=0.41562693777365087;
static double VEC[5];
static void mkvec(){
  double A[5][5]; const double c2[5]={2.0,5.6180339887498949,3.3819660112501051,3.3819660112501051,5.6180339887498949};
  for(int i=0;i<5;i++) for(int j=0;j<5;j++) A[i][j]=0;
  for(int i=0;i<5;i++){ A[i][i]=c2[i]/8.0; A[i][(i+1)%5]-=0.125; A[i][(i+4)%5]-=0.125; }
  double v[5]={1,0.9,1.1,0.8,1.2};
  for(int it=0;it<200000;it++){ double w[5];
    for(int i=0;i<5;i++){ w[i]=0.8*v[i]; for(int j=0;j<5;j++) w[i]-=A[i][j]*v[j]; }
    double nn=0; for(int i=0;i<5;i++) nn+=w[i]*w[i]; nn=sqrt(nn);
    for(int i=0;i<5;i++) v[i]=w[i]/nn; }
  double s=0; for(int i=0;i<5;i++) s+=v[i]; if(s<0) for(int i=0;i<5;i++) v[i]=-v[i];
  double n2=0; for(int i=0;i<5;i++) n2+=v[i]*v[i];
  for(int i=0;i<5;i++) VEC[i]=v[i]*sqrt(5.0/n2);
}
static const char* argval(int ac,char**av,const char*key,const char*def){
  size_t L=strlen(key);
  for(int i=1;i<ac;i++) if(!strncmp(av[i],key,L)&&av[i][L]=='=') return av[i]+L+1;
  return def;
}
static double sphere(int d){ // S_{d-1}
  if(d==2) return 2*M_PI; if(d==3) return 4*M_PI; if(d==4) return 2*M_PI*M_PI; return 2*M_PI;
}

int main(int ac,char**av){
  const char* mode=argval(ac,av,"mode","relax");
  Geo g; g.d=atoi(argval(ac,av,"d","3"));
  int n=atoi(argval(ac,av,"n","64")); g.h=atof(argval(ac,av,"h","0.5"));
  const char* bcs=argval(ac,av,"bc","oct");
  g.bc = !strcmp(bcs,"per")?0 : !strcmp(bcs,"oct")?1 : 2;
  g.tail=atoi(argval(ac,av,"tail","0")); if(g.d<3||g.bc==0) g.tail=0;
  for(int k=0;k<4;k++) g.n[k]=(k<g.d)?n:1;
  g.str[g.d-1]=1; for(int k=g.d-2;k>=0;k--) g.str[k]=g.str[k+1]*g.n[k+1];
  for(int k=g.d;k<4;k++) g.str[k]=0;
  g.N=1; for(int k=0;k<g.d;k++) g.N*=g.n[k];
  g.h2inv=1.0/(g.h*g.h); g.org=(g.bc==1)?0.0:(n-1)/2.0;
  mkvec();
  int TPB=256; long NB=(g.N+TPB-1)/TPB;
  double volw = (g.bc==1)? pow(2.0*n-1.0,(double)g.d) : (double)g.N;
  double tailc = 1.0/((g.d-2)*sphere(g.d));
  printf("# grid.cu real=%zu d=%d n=%d h=%g L=%g bc=%s tail=%d N=%ld mode=%s m=%.12f vec=%.8f,%.8f,%.8f,%.8f,%.8f\n",
         sizeof(real),g.d,n,g.h,n*g.h,bcs,g.tail,g.N,mode,MGAP,VEC[0],VEC[1],VEC[2],VEC[3],VEC[4]);
  fflush(stdout);

  double *dred; CK(cudaMalloc(&dred,64*sizeof(double)));
  unsigned long long *dmx; CK(cudaMalloc(&dmx,8*sizeof(unsigned long long)));

  if(!strcmp(mode,"relax")){
    double J=atof(argval(ac,av,"J","38.39578"));
    double W0=atof(argval(ac,av,"W0","12"));
    int iters=atoi(argval(ac,av,"iters","60000"));
    double tol=atof(argval(ac,av,"tol","1e-9"));
    int every=atoi(argval(ac,av,"every","500"));
    const char* loadf=argval(ac,av,"load","");
    const char* savef=argval(ac,av,"save","");
    const char* saveprof=argval(ac,av,"saveprof","");
    real *f,*vel,*G; size_t sz=(size_t)10*g.N*sizeof(real); long M=10*g.N;
    CK(cudaMalloc(&f,sz)); CK(cudaMalloc(&vel,sz)); CK(cudaMalloc(&G,sz));
    CK(cudaMemset(vel,0,sz)); CK(cudaMemset(f,0,sz));
    long NBT=(M+TPB-1)/TPB;
    const char* tabf=argval(ac,av,"tab","");
    if(tabf[0]){
      static double tb[400000]; double r0,hr; int nr=readtab(tabf,tb,40000,&r0,&hr);
      if(!nr){ fprintf(stderr,"no %s\n",tabf); return 1; }
      double* dtab; CK(cudaMalloc(&dtab,(size_t)nr*10*sizeof(double)));
      CK(cudaMemcpy(dtab,tb,(size_t)nr*10*sizeof(double),cudaMemcpyHostToDevice));
      k_init_rel<<<NB,TPB>>>(g,f,dtab,nr,r0,hr);
      printf("# relax init from %s nr=%d r0=%g hr=%g\n",tabf,nr,r0,hr); fflush(stdout);
      cudaFree(dtab);
    } else if(loadf[0]){
      FILE*fp=fopen(loadf,"rb"); if(!fp){fprintf(stderr,"no %s\n",loadf);return 1;}
      real* hb=(real*)malloc(sz);
      if(fread(hb,sizeof(real),10*g.N,fp)!=(size_t)10*g.N){fprintf(stderr,"short read %s\n",loadf);return 1;}
      fclose(fp); CK(cudaMemcpy(f,hb,sz,cudaMemcpyHostToDevice)); free(hb);
    } else {
      real* hb=(real*)calloc((size_t)10*g.N,sizeof(real)); double S2=0,hd=pow(g.h,(double)g.d);
      for(long i=0;i<g.N;i++){ double r2=0,w=1;
        for(int k=0;k<g.d;k++){ int c=(int)((i/g.str[k])%g.n[k]); double x=(c-g.org)*g.h; r2+=x*x; if(g.bc==1&&c) w*=2; }
        double a=exp(-r2/(2*W0*W0)); S2+=w*hd*a*a;
        for(int x=0;x<5;x++) hb[(5+x)*g.N+i]=(real)(a*VEC[x]); }
      double sc=sqrt(J/(MGAP*S2));
      for(long i=0;i<g.N;i++) for(int x=0;x<5;x++) hb[(5+x)*g.N+i]=(real)((double)hb[(5+x)*g.N+i]*sc);
      CK(cudaMemcpy(f,hb,sz,cudaMemcpyHostToDevice)); free(hb);
    }
    double dtmax=0.9*g.h/sqrt((double)g.d), dt0=0.25*dtmax, dt=dt0, alpha=0.1; int npos=0;
    double hred[NRR],Eprev=1e300,E=0,om=0,Jc=0,Aco=0,gmax=0;
    for(int it=0;it<=iters;it++){
      CK(cudaMemset(dred,0,NRR*sizeof(double))); CK(cudaMemset(dmx,0,8*sizeof(unsigned long long)));
      k_rdiag<<<NB,TPB>>>(g,f,dred,dmx,Aco);
      CK(cudaMemcpy(hred,dred,NRR*sizeof(double),cudaMemcpyDeviceToHost));
      unsigned long long hmx; CK(cudaMemcpy(&hmx,dmx,sizeof(unsigned long long),cudaMemcpyDeviceToHost));
      double S2=hred[1]; om=J/S2; E=hred[0]+0.5*J*om; Jc=om*S2;
      if(g.tail) Aco=hred[8]*tailc;
      k_rgrad<<<NB,TPB>>>(g,f,G,(real)(om*om),Aco);
      CK(cudaMemset(dmx+2,0,sizeof(unsigned long long)));
      k_gmax<<<NB,TPB>>>(g,10,G,dmx+2);
      unsigned long long hg; CK(cudaMemcpy(&hg,dmx+2,sizeof(unsigned long long),cudaMemcpyDeviceToHost));
      gmax=*(double*)&hg;
      if(it%every==0||it==iters){
        printf("REL it=%d dE=%.3e E=%.12g w=%.11g J=%.11g S2=%.11g rms=%.9g umax=%.9g Y0=%.9g A=%.8g gmax=%.3e dt=%.3g\n",
          it,E-Eprev,E,om,Jc,S2,sqrt(hred[3]/S2),sqrt(*(double*)&hmx),1.0+hred[9],Aco,gmax,dt); fflush(stdout);
      }
      if(gmax<tol||it==iters) break;
      double hd3[3]; CK(cudaMemset(dred,0,3*sizeof(double)));
      k_dots<<<NBT,TPB>>>(M,G,vel,dred); CK(cudaMemcpy(hd3,dred,3*sizeof(double),cudaMemcpyDeviceToHost));
      double P=hd3[0], gn=sqrt(hd3[1]), vn=sqrt(hd3[2]);
      if(P>0){ npos++; if(npos>5){ dt=fmin(dt*1.1,dtmax); alpha*=0.99; } }
      else { npos=0; dt=fmax(dt*0.5,0.02*dt0); alpha=0.1; CK(cudaMemset(vel,0,sz)); vn=0; }
      Eprev=E;
      k_fire<<<NBT,TPB>>>(M,f,vel,G,dt,alpha,(gn>0)?vn/gn:0.0);
    }
    if(savef[0]){ real* hb=(real*)malloc(sz); CK(cudaMemcpy(hb,f,sz,cudaMemcpyDeviceToHost));
      FILE*fp=fopen(savef,"wb"); fwrite(hb,sizeof(real),10*g.N,fp); fclose(fp); free(hb); }
    if(saveprof[0]&&g.bc==1){
      real* hb=(real*)malloc(sz); CK(cudaMemcpy(hb,f,sz,cudaMemcpyDeviceToHost));
      FILE*fp=fopen(saveprof,"w");
      for(int i=0;i<g.n[0];i++){ long idx=(long)i*g.str[0]; fprintf(fp,"%.12g",i*g.h);
        for(int c=0;c<5;c++) fprintf(fp," %.14g",1.0+(double)hb[c*g.N+idx]);
        for(int c=5;c<10;c++) fprintf(fp," %.14g",(double)hb[c*g.N+idx]);
        fprintf(fp,"\n"); }
      fclose(fp); free(hb); }
    printf("RELDONE d=%d n=%d h=%g L=%g tail=%d J=%.10g E=%.12g w=%.11g gmax=%.3e\n",
           g.d,n,g.h,n*g.h,g.tail,Jc,E,om,gmax);
    return 0;
  }

  // ---------------- evolve ----------------
  double T=atof(argval(ac,av,"T","1000"));
  double dt=atof(argval(ac,av,"dt","0")); if(dt<=0) dt=0.25*g.h;
  double outev=atof(argval(ac,av,"out","5"));
  int noatt=atoi(argval(ac,av,"noatt","0"));
  int pin=atoi(argval(ac,av,"pin","0"));
  double thr=atof(argval(ac,av,"thr","0.01"));
  int cg=atoi(argval(ac,av,"cg","0"));
  const char* cgf=argval(ac,av,"cgfile","cg.bin");
  double cgev=atof(argval(ac,av,"cgout","200"));
  const char* init=argval(ac,av,"init","noise");
  real *f,*vel,*F; size_t sz=(size_t)15*g.N*sizeof(real); long M=15*g.N;
  CK(cudaMalloc(&f,sz)); CK(cudaMalloc(&vel,sz)); CK(cudaMalloc(&F,sz));
  CK(cudaMemset(f,0,sz)); CK(cudaMemset(vel,0,sz));
  long NBT=(M+TPB-1)/TPB;
  double* dvec; CK(cudaMalloc(&dvec,8*sizeof(double)));
  CK(cudaMemcpy(dvec,VEC,5*sizeof(double),cudaMemcpyHostToDevice));
  if(!strcmp(init,"noise")){
    double rho=atof(argval(ac,av,"rho","1e-3"));
    int nsm=atoi(argval(ac,av,"smooth","320"));
    unsigned int seed=(unsigned int)atoi(argval(ac,av,"seed","1"));
    real *nz,*nz2; CK(cudaMalloc(&nz,(size_t)2*g.N*sizeof(real))); CK(cudaMalloc(&nz2,(size_t)2*g.N*sizeof(real)));
    k_noise<<<NB,TPB>>>(g,nz,seed);
    for(int s=0;s<nsm;s++){ k_smooth<<<NB,TPB>>>(g,nz,nz2,2,0.1); real*t=nz;nz=nz2;nz2=t; }
    CK(cudaMemset(dred,0,2*sizeof(double))); k_nsum<<<NB,TPB>>>(g,nz,dred);
    double hs[2]; CK(cudaMemcpy(hs,dred,2*sizeof(double),cudaMemcpyDeviceToHost));
    double mean=hs[0]/hs[1], scale=sqrt(rho/(MGAP*mean));
    k_mkpsi<<<NB,TPB>>>(g,nz,f,vel,scale,MGAP,dvec);
    printf("# noise init rho=%g smooth=%d seed=%u <|Psi|^2>_1=%g scale=%g\n",rho,nsm,seed,mean,scale);
    cudaFree(nz); cudaFree(nz2);
  } else if(!strcmp(init,"radial")){
    const char* tabf=argval(ac,av,"tab","prof.txt");
    static double tb[400000]; double r0,hr; int nr=readtab(tabf,tb,40000,&r0,&hr);
    if(!nr){ fprintf(stderr,"no %s\n",tabf); return 1; }
    double *dtab; CK(cudaMalloc(&dtab,(size_t)nr*10*sizeof(double)));
    CK(cudaMemcpy(dtab,tb,(size_t)nr*10*sizeof(double),cudaMemcpyHostToDevice));
    double om0=atof(argval(ac,av,"om","0.4"));
    int nl=atoi(argval(ac,av,"nl","1"));
    double sep=atof(argval(ac,av,"sep","0")), vb=atof(argval(ac,av,"vb","0"));
    double phase=atof(argval(ac,av,"phase","0"));
    int orbit=atoi(argval(ac,av,"orbit","0"));
    double cen[8]={0,0,0,0,0,0,0,0},velo[8]={0,0,0,0,0,0,0,0};
    if(nl==2){ cen[0]=-sep/2; cen[4]=sep/2;
      if(orbit){ velo[1]=vb; velo[5]=-vb; } else { velo[0]=vb; velo[4]=-vb; } }
    int pertl=0; double pe=0; const char* pp=argval(ac,av,"pert","");
    if(pp[0]){ char buf[64]; strncpy(buf,pp,63); buf[63]=0; char*cl=strchr(buf,':');
      if(cl){*cl=0; pe=atof(cl+1);} pertl=!strcmp(buf,"l1")?1:!strcmp(buf,"l2")?2:!strcmp(buf,"m2")?3:!strcmp(buf,"rand")?4:0; }
    double *dc,*dv; CK(cudaMalloc(&dc,8*sizeof(double))); CK(cudaMalloc(&dv,8*sizeof(double)));
    CK(cudaMemcpy(dc,cen,8*sizeof(double),cudaMemcpyHostToDevice));
    CK(cudaMemcpy(dv,velo,8*sizeof(double),cudaMemcpyHostToDevice));
    double ybg=atof(argval(ac,av,"ybg","1"));
    k_init_radial<<<NB,TPB>>>(g,f,vel,dtab,nr,r0,hr,om0,dc,dv,phase,nl,pertl,pe,
                              (unsigned int)atoi(argval(ac,av,"seed","1")),ybg);
    printf("# ybg=%g\n",ybg);
    printf("# radial init tab=%s nr=%d r0=%g hr=%g om=%g nl=%d sep=%g vb=%g orbit=%d phase=%g pert=%s(%d,%g)\n",
           tabf,nr,r0,hr,om0,nl,sep,vb,orbit,phase,pp,pertl,pe);
  } else { fprintf(stderr,"unknown init %s\n",init); return 1; }

  long ncoarse=1; if(cg>0){ for(int k=0;k<g.d;k++) ncoarse*=(g.n[k]+cg-1)/cg; }
  float* dcg=0; FILE* cgfp=0;
  if(cg>0){ CK(cudaMalloc(&dcg,(size_t)3*ncoarse*sizeof(float)));
    cgfp=fopen(cgf,"wb"); int hdr[8]={g.d,n,cg,(int)ncoarse,0,0,0,0}; fwrite(hdr,4,8,cgfp); }
  double* dpm; CK(cudaMalloc(&dpm,8*sizeof(double)));
  double Rc=atof(argval(ac,av,"Rc","0")); int nb=atoi(argval(ac,av,"nb","60"));
  double drb=atof(argval(ac,av,"drb","1.0"));
  double *dsp=0,*dpr=0; unsigned long long* dpk=0;
  if(Rc>0){ CK(cudaMalloc(&dsp,NSP*sizeof(double))); CK(cudaMalloc(&dpr,4*nb*sizeof(double)));
            CK(cudaMalloc(&dpk,sizeof(unsigned long long))); }
  long nst=(long)llround(T/dt), oev=(long)llround(outev/dt), cev=(long)llround(cgev/dt);
  if(oev<1) oev=1; if(cev<1) cev=1;
  printf("# D t E Ekin Egrad Epot J Vol S2 S2sq Q2 Phi S2r2 Nabove Xc S2r Src S2sqr2 Qr2 Quad0 Quad2 maxa2 minY maxY\n");
  fflush(stdout);
  double Aco=0;
  if(g.tail){ // warm up the monopole coefficient before the first force evaluation
    CK(cudaMemset(dred,0,NRED*sizeof(double))); CK(cudaMemset(dmx,0,8*sizeof(unsigned long long)));
    k_diag<<<NB,TPB>>>(g,f,vel,dred,dmx,thr,0.0);
    double hw[NRED]; CK(cudaMemcpy(hw,dred,NRED*sizeof(double),cudaMemcpyDeviceToHost));
    Aco=hw[14]*tailc; printf("# tail warmup A=%.8g\n",Aco); fflush(stdout);
  }
  k_force<<<NB,TPB>>>(g,f,F,noatt,Aco);
  if(pin){ CK(cudaMemset(dpm,0,5*sizeof(double))); k_forcemean<<<NB,TPB>>>(g,F,dpm);
    double hm[5]; CK(cudaMemcpy(hm,dpm,5*sizeof(double),cudaMemcpyDeviceToHost));
    for(int x=0;x<5;x++) hm[x]/=volw; CK(cudaMemcpy(dpm,hm,5*sizeof(double),cudaMemcpyHostToDevice));
    k_pin<<<NB,TPB>>>(g,F,dpm); }
  for(long st=0;st<=nst;st++){
    if(st%oev==0){
      CK(cudaMemset(dred,0,NRED*sizeof(double))); CK(cudaMemset(dmx,0,8*sizeof(unsigned long long)));
      k_diag<<<NB,TPB>>>(g,f,vel,dred,dmx,thr,Aco);
      double hr_[NRED]; CK(cudaMemcpy(hr_,dred,NRED*sizeof(double),cudaMemcpyDeviceToHost));
      unsigned long long hm2[3]; CK(cudaMemcpy(hm2,dmx,3*sizeof(unsigned long long),cudaMemcpyDeviceToHost));
      double mxa=*(double*)&hm2[0], mY=-dunkey(hm2[1]), yMx=dunkey(hm2[2]);
      if(g.tail) Aco=hr_[14]*tailc;
      printf("D %.4f",st*dt); for(int q=0;q<NRED;q++) printf(" %.10g",hr_[q]);
      printf(" %.8g %.8g %.8g\n",mxa,mY,yMx);
      if(Rc>0 && mxa>0){
        unsigned long long big=(unsigned long long)g.N; CK(cudaMemcpy(dpk,&big,sizeof(big),cudaMemcpyHostToDevice));
        k_findpeak<<<NB,TPB>>>(g,f,mxa*(1-1e-12),dpk);
        unsigned long long ipk; CK(cudaMemcpy(&ipk,dpk,sizeof(ipk),cudaMemcpyDeviceToHost));
        if(ipk<(unsigned long long)g.N){
          CK(cudaMemset(dsp,0,NSP*sizeof(double))); CK(cudaMemset(dpr,0,4*nb*sizeof(double)));
          k_sphere<<<NB,TPB>>>(g,f,vel,(long)ipk,Rc,Aco,dsp,nb,drb,dpr);
          double hs[NSP]; CK(cudaMemcpy(hs,dsp,NSP*sizeof(double),cudaMemcpyDeviceToHost));
          int pc[4]={0,0,0,0}; for(int k=0;k<g.d;k++) pc[k]=(int)(((long)ipk/g.str[k])%g.n[k]);
          printf("P %.4f ix=%d,%d,%d,%d Jc=%.8g Ec=%.8g S2c=%.8g wc=%.8g rmsc=%.6g Vc=%.8g Epotc=%.8g Ekinc=%.8g Egradc=%.8g\n",
            st*dt,pc[0],pc[1],pc[2],pc[3],hs[1],hs[2],hs[3],(hs[3]>0?hs[1]/hs[3]:0.0),
            (hs[3]>0?sqrt(hs[4]/hs[3]):0.0),hs[0],hs[5],hs[6],hs[7]);
          if(st%cev==0){ double hp[4*256]; if(nb<=256){
            CK(cudaMemcpy(hp,dpr,4*nb*sizeof(double),cudaMemcpyDeviceToHost));
            printf("PR %.4f",st*dt);
            for(int b=0;b<nb;b++) printf(" %.6g",hp[b]>0?hp[nb+b]/hp[b]:0.0);
            printf(" |");
            for(int b=0;b<nb;b++) printf(" %.6g",hp[b]>0?1.0+hp[2*nb+b]/hp[b]:1.0);
            printf("\n"); } }
        }
      } fflush(stdout);
      if(!(hr_[0]==hr_[0])){ printf("NAN\n"); break; }
    }
    if(cg>0 && st%cev==0){
      CK(cudaMemset(dcg,0,(size_t)3*ncoarse*sizeof(float)));
      k_coarse<<<NB,TPB>>>(g,f,vel,dcg,cg,ncoarse);
      float* hc=(float*)malloc((size_t)3*ncoarse*sizeof(float));
      CK(cudaMemcpy(hc,dcg,(size_t)3*ncoarse*sizeof(float),cudaMemcpyDeviceToHost));
      float tt=(float)(st*dt); fwrite(&tt,4,1,cgfp); fwrite(hc,4,3*ncoarse,cgfp); fflush(cgfp); free(hc);
    }
    k_kick<<<NBT,TPB>>>(M,vel,F,(real)(0.5*dt));
    k_drift<<<NBT,TPB>>>(M,f,vel,(real)dt);
    k_force<<<NB,TPB>>>(g,f,F,noatt,Aco);
    if(pin){ CK(cudaMemset(dpm,0,5*sizeof(double))); k_forcemean<<<NB,TPB>>>(g,F,dpm);
      double hm[5]; CK(cudaMemcpy(hm,dpm,5*sizeof(double),cudaMemcpyDeviceToHost));
      for(int x=0;x<5;x++) hm[x]/=volw; CK(cudaMemcpy(dpm,hm,5*sizeof(double),cudaMemcpyHostToDevice));
      k_pin<<<NB,TPB>>>(g,F,dpm); }
    k_kick<<<NBT,TPB>>>(M,vel,F,(real)(0.5*dt));
  }
  if(cgfp) fclose(cgfp);
  printf("DONE\n");
  return 0;
}
