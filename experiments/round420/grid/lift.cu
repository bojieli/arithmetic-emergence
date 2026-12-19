// round420/grid : full 125-component (x,y,z cell) grid evolution of the round406 revised rule, used to
// measure the y-residue ("transverse") instability of round412's lumps on a d-dimensional grid.
//
// chi = X - 1 on a d-dim spatial grid, 125 cell components c = 25x + 5y + z.
//   V(X) = <X^2 M0 X^2>/8,  M0 = (4 - S_x - S_x^+ - S_y - S_y^+)/8,  < > = mean over the 125 components
//   S_x X(x,y,z) = X(x+1,y,z),  S_y X(x,y,z) = X(x,y+1,z+x)      (the twisted step)
//   T X(x,y,z) = X(x,y,z) - 0.8 sum_z' cos(2 pi (z-z')/5) X(x,y,z')      (T^2 = 1)
//   V_new = [V(X) + V(TX)]/2
//   X_tt = Lap X - (1/4)[ X.(M0 X^2) + T( (TX).(M0 (TX)^2) ) ]
// Checks against the 15-field reduced sector: starting y-uniform with z-momenta {0,2,3} the j=1,2
// y-Fourier amplitudes must stay at round-off, and E and J must match grid.cu.
// Charge density = <X_t . (Jz X)>, Jz(z,z') = [sin(2 pi (z-z')/5) + 2 sin(4 pi (z-z')/5)]/5.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <cuda_runtime.h>
typedef double real;
#define CK(x) do{cudaError_t e_=(x); if(e_){fprintf(stderr,"CUDA %s line %d: %s\n",#x,__LINE__,cudaGetErrorString(e_));exit(1);} }while(0)
#define NCMP 125

struct Geo { int d, bc, n[4]; long str[4]; long N; double h, h2inv, org; };
__device__ __constant__ int SX[125],SXD[125],SY[125],SYD[125];
__device__ __constant__ double TZ[25], JZ[25], CO2[5];

__device__ __forceinline__ void neigh(const Geo g,long i,long*np,long*nm,int*co){
  for(int k=0;k<g.d;k++){ int ck=(int)((i/g.str[k])%g.n[k]); co[k]=ck; long s=g.str[k];
    if(g.bc==0){ np[k]=(ck==g.n[k]-1)? i-s*(g.n[k]-1):i+s; nm[k]=(ck==0)? i+s*(g.n[k]-1):i-s; }
    else { np[k]=(ck==g.n[k]-1)? -1:i+s; nm[k]=(ck==0)? i+s:i-s; } }
}
__device__ __forceinline__ double wtof(const Geo g,const int*co){
  if(g.bc!=1) return 1.0; double w=1.0; for(int k=0;k<g.d;k++) if(co[k]) w*=2.0; return w; }

__global__ void k_sq(long M,const real*chi,real*v){   // v = X^2, X = 1+chi
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=M) return; real x=1.0+chi[i]; v[i]=x*x; }
__global__ void k_sq2(long M,const real*xt,real*v){   // v = xt^2 (xt already a full field)
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=M) return; v[i]=xt[i]*xt[i]; }
__global__ void k_M0(const Geo g,const real*v,real*w){
  long t=blockIdx.x*(long)blockDim.x+threadIdx.x; if(t>=NCMP*g.N) return;
  long i=t%g.N; int c=(int)(t/g.N);
  w[t]=(4.0*v[t]-v[(long)SX[c]*g.N+i]-v[(long)SXD[c]*g.N+i]-v[(long)SY[c]*g.N+i]-v[(long)SYD[c]*g.N+i])*0.125;
}
__global__ void k_mulX(long M,const real*chi,const real*w,real*o){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=M) return; o[i]=(1.0+chi[i])*w[i]; }
__global__ void k_mul(long M,const real*a,const real*w,real*o){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=M) return; o[i]=a[i]*w[i]; }
__global__ void k_Tx(const Geo g,const real*chi,real*o,int fromchi){ // o = T X (or T of a plain field)
  long t=blockIdx.x*(long)blockDim.x+threadIdx.x; if(t>=NCMP*g.N) return;
  long i=t%g.N; int c=(int)(t/g.N), z=c%5, xy=c-z;
  double s=0;
  for(int zp=0;zp<5;zp++){ long tt=(long)(xy+zp)*g.N+i; double val=fromchi? 1.0+chi[tt] : chi[tt];
    s+=TZ[z*5+zp]*val; }
  o[t]=s;
}
__global__ void k_JX(const Geo g,const real*chi,real*o){
  long t=blockIdx.x*(long)blockDim.x+threadIdx.x; if(t>=NCMP*g.N) return;
  long i=t%g.N; int c=(int)(t/g.N), z=c%5, xy=c-z;
  double s=0; for(int zp=0;zp<5;zp++) s+=JZ[z*5+zp]*(1.0+chi[(long)(xy+zp)*g.N+i]);
  o[t]=s;
}
__global__ void k_lap(const Geo g,const real*chi,real*o,double A){ // one thread per site, loop over comps
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=g.N) return;
  long np[4],nm[4]; int co[4]; neigh(g,i,np,nm,co);
  double gh[4]={0,0,0,0};
  if(A!=0.0) for(int k=0;k<g.d;k++) if(np[k]<0){ double r2=0;
      for(int q=0;q<g.d;q++){ double x=(q==k)? g.n[q]*g.h : co[q]*g.h; r2+=x*x; }
      gh[k]=-A*pow(r2,-(g.d-2)*0.5); }
  for(int c=0;c<NCMP;c++){ const real* fc=chi+(long)c*g.N; real x0=fc[i],s=0;
    for(int k=0;k<g.d;k++){ s+=(np[k]>=0)? fc[np[k]] : (real)gh[k]; if(nm[k]>=0) s+=fc[nm[k]]; }
    o[(long)c*g.N+i]=(s-(real)(2*g.d)*x0)*g.h2inv; }
}
__global__ void k_srcsum(const Geo g,const real*lapc,const real*F,double*out){
  __shared__ double sh[256];
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; double v=0;
  if(i<g.N){ int co[4]; for(int k=0;k<g.d;k++) co[k]=(int)((i/g.str[k])%g.n[k]);
    double w=wtof(g,co),acc=0;
    for(int c=0;c<NCMP;c++){ long t=(long)c*g.N+i; acc+=(double)lapc[t]-(double)F[t]; }
    v=w*acc; }
  sh[threadIdx.x]=v; __syncthreads();
  for(int s=blockDim.x/2;s>0;s>>=1){ if(threadIdx.x<s) sh[threadIdx.x]+=sh[threadIdx.x+s]; __syncthreads(); }
  if(threadIdx.x==0) atomicAdd(out,sh[0]);
}
__global__ void k_force(long M,real*F,const real*lapc,const real*G,const real*TG){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=M) return;
  F[i]=lapc[i]-0.25*(G[i]+TG[i]); }
__global__ void k_kick(long M,real*vel,const real*F,double c){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=M) return; vel[i]+=c*F[i]; }
__global__ void k_drift(long M,real*f,const real*vel,double c){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=M) return; f[i]+=c*vel[i]; }

__global__ void k_red(const Geo g,const real*a,const real*b,double*out,int slot){
  __shared__ double sh[256];
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x;
  double v=0;
  if(i<g.N){ int co[4]; for(int k=0;k<g.d;k++) co[k]=(int)((i/g.str[k])%g.n[k]);
    double w=wtof(g,co),acc=0;
    for(int c=0;c<NCMP;c++){ long t=(long)c*g.N+i; acc+=a[t]*b[t]; }
    v=w*acc; }
  sh[threadIdx.x]=v; __syncthreads();
  for(int s=blockDim.x/2;s>0;s>>=1){ if(threadIdx.x<s) sh[threadIdx.x]+=sh[threadIdx.x+s]; __syncthreads(); }
  if(threadIdx.x==0) atomicAdd(out+slot,sh[0]);
}
// y-Fourier amplitudes of chi: |c_j|^2 summed over x,z and sites, j=0,1,2
__global__ void k_yfour(const Geo g,const real*chi,double*out){
  __shared__ double sh[256];
  long t=blockIdx.x*(long)blockDim.x+threadIdx.x;
  double a[3]={0,0,0};
  if(t<25*g.N){ long i=t%g.N; int xz=(int)(t/g.N); int x=xz/5, z=xz%5;
    int co[4]; for(int k=0;k<g.d;k++) co[k]=(int)((i/g.str[k])%g.n[k]); double w=wtof(g,co);
    double v[5]; for(int y=0;y<5;y++) v[y]=chi[(long)(25*x+5*y+z)*g.N+i];
    for(int j=0;j<3;j++){ double cr=0,ci=0;
      for(int y=0;y<5;y++){ cr+=v[y]*CO2[(j*y)%5]; ci-=v[y]*sin(6.283185307179586*j*y/5.0); }
      a[j]=w*(cr*cr+ci*ci); }
  }
  for(int q=0;q<3;q++){ sh[threadIdx.x]=a[q]; __syncthreads();
    for(int s=blockDim.x/2;s>0;s>>=1){ if(threadIdx.x<s) sh[threadIdx.x]+=sh[threadIdx.x+s]; __syncthreads(); }
    if(threadIdx.x==0) atomicAdd(out+q,sh[0]); __syncthreads(); }
}
__global__ void k_maxa(const Geo g,const real*chi,unsigned long long*mx){
  long t=blockIdx.x*(long)blockDim.x+threadIdx.x; if(t>=NCMP*g.N) return;
  atomicMax(mx,(unsigned long long)__double_as_longlong(fabs((double)chi[t]))); }

// ---- initial condition from a radial (Y[5],u[5]) table ----
__global__ void k_init(const Geo g,real*chi,real*vel,const double*tab,int nr,double r0,double hr,
                       double om,double eps,unsigned int seed){
  long i=blockIdx.x*(long)blockDim.x+threadIdx.x; if(i>=g.N) return;
  int co[4]; double r2=0;
  for(int k=0;k<g.d;k++){ co[k]=(int)((i/g.str[k])%g.n[k]); double x=(co[k]-g.org)*g.h; r2+=x*x; }
  double r=sqrt(r2);
  double Yv[5],uv[5];
  if(r>=r0+(nr-1)*hr){ for(int c=0;c<5;c++){ Yv[c]=1; uv[c]=0; } }
  else { double t=(r-r0)/hr; int j=(int)floor(t); double w1=t-j;
    if(j<0){ j=0; w1=0; } if(j>=nr-1){ j=nr-2; w1=1; }
    for(int c=0;c<5;c++){ Yv[c]=tab[j*10+c]*(1-w1)+tab[(j+1)*10+c]*w1;
      uv[c]=tab[j*10+5+c]*(1-w1)+tab[(j+1)*10+5+c]*w1; } }
  // y-nonuniform random seed, localised on the lump, y-mean removed
  for(int x=0;x<5;x++) for(int z=0;z<5;z++){
    double m=0,tmp[5];
    for(int y=0;y<5;y++){ unsigned int s=seed^(unsigned int)(i*2654435761u)^(unsigned int)((25*x+5*y+z)*2246822519u);
      s^=s<<13; s^=s>>17; s^=s<<5; tmp[y]=((double)(s&0xffffffu)/16777215.0)*2.0-1.0; m+=tmp[y]; }
    m*=0.2;
    double th=6.283185307179586*2.0*z/5.0;
    double base=Yv[x]+1.4142135623730951*uv[x]*cos(th)-1.0;
    double vbase=1.4142135623730951*uv[x]*om*sin(th);
    for(int y=0;y<5;y++){ long t=(long)(25*x+5*y+z)*g.N+i;
      chi[t]=base+eps*uv[x]*(tmp[y]-m); vel[t]=vbase; }
  }
}
static const char* argval(int ac,char**av,const char*k,const char*def){
  size_t L=strlen(k); for(int i=1;i<ac;i++) if(!strncmp(av[i],k,L)&&av[i][L]=='=') return av[i]+L+1; return def; }

int main(int ac,char**av){
  Geo g; g.d=atoi(argval(ac,av,"d","3"));
  int n=atoi(argval(ac,av,"n","120")); g.h=atof(argval(ac,av,"h","0.5"));
  const char* bcs=argval(ac,av,"bc","oct"); g.bc=!strcmp(bcs,"per")?0:1;
  for(int k=0;k<4;k++) g.n[k]=(k<g.d)?n:1;
  g.str[g.d-1]=1; for(int k=g.d-2;k>=0;k--) g.str[k]=g.str[k+1]*g.n[k+1];
  for(int k=g.d;k<4;k++) g.str[k]=0;
  g.N=1; for(int k=0;k<g.d;k++) g.N*=g.n[k];
  g.h2inv=1.0/(g.h*g.h); g.org=(g.bc==1)?0.0:(n-1)/2.0;
  // cell-index tables
  int sx[125],sxd[125],sy[125],syd[125];
  for(int x=0;x<5;x++) for(int y=0;y<5;y++) for(int z=0;z<5;z++){ int c=25*x+5*y+z;
    sx [c]=25*((x+1)%5)+5*y+z;
    sxd[c]=25*((x+4)%5)+5*y+z;
    sy [c]=25*x+5*((y+1)%5)+((z+x)%5);
    syd[c]=25*x+5*((y+4)%5)+((z-x+5)%5); }
  double tz[25],jz[25],co2[5];
  for(int z=0;z<5;z++) for(int zp=0;zp<5;zp++){ int dz=((z-zp)%5+5)%5;
    tz[z*5+zp]=(z==zp?1.0:0.0)-0.8*cos(2*M_PI*dz/5.0);
    jz[z*5+zp]=(sin(2*M_PI*dz/5.0)+2*sin(4*M_PI*dz/5.0))/5.0; }
  for(int k=0;k<5;k++) co2[k]=cos(2*M_PI*k/5.0);
  CK(cudaMemcpyToSymbol(SX,sx,sizeof(sx))); CK(cudaMemcpyToSymbol(SXD,sxd,sizeof(sxd)));
  CK(cudaMemcpyToSymbol(SY,sy,sizeof(sy))); CK(cudaMemcpyToSymbol(SYD,syd,sizeof(syd)));
  CK(cudaMemcpyToSymbol(TZ,tz,sizeof(tz))); CK(cudaMemcpyToSymbol(JZ,jz,sizeof(jz)));
  CK(cudaMemcpyToSymbol(CO2,co2,sizeof(co2)));

  long M=(long)NCMP*g.N; int TPB=256;
  long NBM=(M+TPB-1)/TPB, NBS=(g.N+TPB-1)/TPB, NB25=((long)25*g.N+TPB-1)/TPB;
  double hd=pow(g.h,(double)g.d);
  printf("# lift.cu d=%d n=%d h=%g L=%g bc=%s N=%ld mem=%.2fGB\n",g.d,n,g.h,n*g.h,bcs,g.N,6.0*M*8/1e9);
  fflush(stdout);
  real *chi,*vel,*F,*A,*B,*Cc;
  CK(cudaMalloc(&chi,M*sizeof(real))); CK(cudaMalloc(&vel,M*sizeof(real)));
  CK(cudaMalloc(&F,M*sizeof(real))); CK(cudaMalloc(&A,M*sizeof(real)));
  CK(cudaMalloc(&B,M*sizeof(real))); CK(cudaMalloc(&Cc,M*sizeof(real)));
  double *dred; CK(cudaMalloc(&dred,16*sizeof(double)));
  unsigned long long* dmx; CK(cudaMalloc(&dmx,4*sizeof(unsigned long long)));

  const char* tabf=argval(ac,av,"tab","prof.txt");
  static double tb[400000]; int nr=0; double r0=0,r1=0;
  { FILE*fp=fopen(tabf,"r"); if(!fp){fprintf(stderr,"no %s\n",tabf);return 1;}
    while(nr<40000){ double row[11]; int ok=1;
      for(int c=0;c<11;c++) if(fscanf(fp,"%lf",&row[c])!=1){ok=0;break;}
      if(!ok) break; if(nr==0) r0=row[0]; if(nr==1) r1=row[0];
      for(int c=0;c<10;c++) tb[nr*10+c]=row[c+1]; nr++; } fclose(fp); }
  double hr=r1-r0, om=atof(argval(ac,av,"om","0.3617771")), eps=atof(argval(ac,av,"eps","1e-3"));
  double *dtab; CK(cudaMalloc(&dtab,(size_t)nr*10*sizeof(double)));
  CK(cudaMemcpy(dtab,tb,(size_t)nr*10*sizeof(double),cudaMemcpyHostToDevice));
  k_init<<<NBS,TPB>>>(g,chi,vel,dtab,nr,r0,hr,om,eps,(unsigned)atoi(argval(ac,av,"seed","1")));
  printf("# init tab=%s nr=%d r0=%g hr=%g om=%g eps=%g\n",tabf,nr,r0,hr,om,eps); fflush(stdout);

  double T=atof(argval(ac,av,"T","400")), dt=atof(argval(ac,av,"dt","0"));
  if(dt<=0) dt=0.25*g.h;
  double outev=atof(argval(ac,av,"out","5"));
  long nst=(long)llround(T/dt), oev=(long)llround(outev/dt); if(oev<1) oev=1;

  double Aco=0.0, tailc=(g.bc==1&&g.d>=3)? 1.0/((g.d-2)*(g.d==3?4*M_PI:2*M_PI*M_PI)) : 0.0;
  double* dsrc; CK(cudaMalloc(&dsrc,sizeof(double)));
  // F(chi) ; A=G, B=TG, Cc scratch
  auto force=[&](void){
    k_sq<<<NBM,TPB>>>(M,chi,Cc);        // Cc = X^2
    k_M0<<<NBM,TPB>>>(g,Cc,A);          // A  = M0 X^2
    k_mulX<<<NBM,TPB>>>(M,chi,A,B);     // B  = X.(M0 X^2) = G
    k_Tx<<<NBM,TPB>>>(g,chi,A,1);       // A  = T X
    k_sq2<<<NBM,TPB>>>(M,A,Cc);         // Cc = (TX)^2
    k_M0<<<NBM,TPB>>>(g,Cc,F);          // F  = M0 (TX)^2  (scratch)
    k_mul<<<NBM,TPB>>>(M,A,F,Cc);       // Cc = (TX).(M0 (TX)^2)
    k_Tx<<<NBM,TPB>>>(g,Cc,A,0);        // A  = T[ ... ]
    k_lap<<<NBS,TPB>>>(g,chi,Cc,Aco);       // Cc = Lap chi
    k_force<<<NBM,TPB>>>(M,F,Cc,B,A);   // F = Lap - (G + TG)/4
  };
  auto diag=[&](double t){
    double h_[16]; CK(cudaMemset(dred,0,16*sizeof(double))); CK(cudaMemset(dmx,0,4*sizeof(unsigned long long)));
    k_red<<<NBS,TPB>>>(g,vel,vel,dred,0);           // Ekin*
    k_lap<<<NBS,TPB>>>(g,chi,Cc,Aco); k_red<<<NBS,TPB>>>(g,chi,Cc,dred,1);   // -Egrad*
    k_sq<<<NBM,TPB>>>(M,chi,Cc); k_M0<<<NBM,TPB>>>(g,Cc,A);
    k_red<<<NBS,TPB>>>(g,Cc,A,dred,2);              // sum X^2 (M0 X^2)
    k_Tx<<<NBM,TPB>>>(g,chi,A,1); k_sq2<<<NBM,TPB>>>(M,A,Cc); k_M0<<<NBM,TPB>>>(g,Cc,B);
    k_red<<<NBS,TPB>>>(g,Cc,B,dred,3);              // sum (TX)^2 (M0 (TX)^2)
    k_JX<<<NBM,TPB>>>(g,chi,A); k_red<<<NBS,TPB>>>(g,vel,A,dred,4);      // charge
    k_yfour<<<NB25,TPB>>>(g,chi,dred+5);
    k_maxa<<<NBM,TPB>>>(g,chi,dmx);
    CK(cudaMemcpy(h_,dred,16*sizeof(double),cudaMemcpyDeviceToHost));
    unsigned long long hm; CK(cudaMemcpy(&hm,dmx,sizeof(unsigned long long),cudaMemcpyDeviceToHost));
    double Ek=h_[0]*hd/250.0, Eg=-h_[1]*hd/250.0, Ep=(h_[2]+h_[3])*hd/(125.0*16.0);
    double Jq=h_[4]*hd/125.0;
    printf("D %.4f E=%.12g Ekin=%.8g Egrad=%.8g Epot=%.8g J=%.10g c0=%.10e c1=%.10e c2=%.10e maxchi=%.6g\n",
      t,Ek+Eg+Ep,Ek,Eg,Ep,Jq,sqrt(h_[5]*hd),sqrt(h_[6]*hd),sqrt(h_[7]*hd),*(double*)&hm);
    fflush(stdout);
    return Ek+Eg+Ep;
  };
  auto upA=[&](void){ if(tailc==0.0) return; force();
    CK(cudaMemset(dsrc,0,sizeof(double))); k_srcsum<<<NBS,TPB>>>(g,Cc,F,dsrc);
    double hs; CK(cudaMemcpy(&hs,dsrc,sizeof(double),cudaMemcpyDeviceToHost));
    Aco=hs*hd/125.0*tailc; };
  upA(); upA();
  printf("# tail A=%.8g\n",Aco); fflush(stdout);
  force();
  for(long st=0;st<=nst;st++){
    if(st%oev==0){ double E=diag(st*dt); if(!(E==E)){printf("NAN\n");break;} upA(); }
    k_kick<<<NBM,TPB>>>(M,vel,F,0.5*dt);
    k_drift<<<NBM,TPB>>>(M,chi,vel,dt);
    force();
    k_kick<<<NBM,TPB>>>(M,vel,F,0.5*dt);
  }
  printf("DONE\n");
  return 0;
}
