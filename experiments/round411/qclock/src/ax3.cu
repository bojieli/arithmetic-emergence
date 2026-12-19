// ax3.cu : full 3D Cartesian version of ax.cu (same 15-field equations), kick direction n for the closed 15-field sector of the revised counter rule
//   X = Y_i + psi_i e^{i theta} + c.c.   (i = x residue 0..4),  Y real, psi complex (counter harmonic 2)
//   L = sum_i [ Ydot^2/2 - |grad Y|^2/2 + |psidot|^2 - |grad psi|^2 ] - V
//   V = s B s/8 + (Y psi)^+ C (Y psi) + (psi^2)^+ D (psi^2)/4 ,  s = Y^2 + 2|psi|^2
// (verified against the 25-component force of round406/lift/evolve.cpp, test/closure.py)
// Hamiltonian form with optional gauge potential Phi(z,t) coupled to the conserved charge:
//   H = |p|^2 + Phi*i(p psibar - pbar psi) + |grad psi|^2 + ... ; Phi-flow is a local phase rotation.
// Integrator: Strang splitting (rot, kick, drift, kick, rot) in Verlet or Yoshida-4 composition.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <string>
#include <vector>
#include <map>
using namespace std;
typedef double R;
#define NF 30  // 0-4 Y, 5-9 piY, 10-14 psi_r, 15-19 psi_i, 20-24 p_r, 25-29 p_i
__constant__ R cB[25], cC[25], cD[25];
struct Grid { int NR, NZ; R h, z0; };
#define CK(x) do{cudaError_t e=(x); if(e!=cudaSuccess){fprintf(stderr,"CUDA %s line %d: %s\n",#x,__LINE__,cudaGetErrorString(e));exit(1);}}while(0)


__device__ void mv(const R*M,const R*x,R*y){for(int i=0;i<5;i++){R s=0;for(int j=0;j<5;j++)s+=M[5*i+j]*x[j];y[i]=s;}}
// derivative of V: dY (per Y_i) and dpsibar (re,im) per psi_i ; returns V
__device__ R locV(const R*Y,const R*pr,const R*pi,R*dY,R*dr,R*di,bool wantd){
  R s[5],wr[5],wi[5],qr[5],qi[5],Bs[5],Cr[5],Ci[5],Dr[5],Di[5];
  for(int i=0;i<5;i++){s[i]=Y[i]*Y[i]+2*(pr[i]*pr[i]+pi[i]*pi[i]);wr[i]=Y[i]*pr[i];wi[i]=Y[i]*pi[i];
    qr[i]=pr[i]*pr[i]-pi[i]*pi[i];qi[i]=2*pr[i]*pi[i];}
  mv(cB,s,Bs);mv(cC,wr,Cr);mv(cC,wi,Ci);mv(cD,qr,Dr);mv(cD,qi,Di);
  R V=0;
  for(int i=0;i<5;i++){V+=s[i]*Bs[i]/8+wr[i]*Cr[i]+wi[i]*Ci[i]+(qr[i]*Dr[i]+qi[i]*Di[i])/4;
    if(wantd){
      dY[i]=Y[i]*Bs[i]/2+2*(pr[i]*Cr[i]+pi[i]*Ci[i]);
      dr[i]=pr[i]*Bs[i]/2+Y[i]*Cr[i]+(pr[i]*Dr[i]+pi[i]*Di[i])/2;
      di[i]=pi[i]*Bs[i]/2+Y[i]*Ci[i]+(pr[i]*Di[i]-pi[i]*Dr[i])/2;}}
  return V;
}
struct G3 { int N; R h, x0; };
__device__ R lap3(const R*F,int N,R h,int ix,int iy,int iz){
  size_t sx=1,sy=N,sz=(size_t)N*N; size_t o=ix*sx+iy*sy+iz*sz; R f0=F[o];
  R s=-90*f0; // 3 * (-30)
  s+= -F[o-2*sx]+16*F[o-sx]+16*F[o+sx]-F[o+2*sx];
  s+= -F[o-2*sy]+16*F[o-sy]+16*F[o+sy]-F[o+2*sy];
  s+= -F[o-2*sz]+16*F[o-sz]+16*F[o+sz]-F[o+2*sz];
  return s/(12*h*h);
}
__device__ void grad3(const R*F,int N,R h,int ix,int iy,int iz,R*gx,R*gy,R*gz){
  size_t sx=1,sy=N,sz=(size_t)N*N; size_t o=ix*sx+iy*sy+iz*sz;
  *gx=(F[o-2*sx]-8*F[o-sx]+8*F[o+sx]-F[o+2*sx])/(12*h);
  *gy=(F[o-2*sy]-8*F[o-sy]+8*F[o+sy]-F[o+2*sy])/(12*h);
  *gz=(F[o-2*sz]-8*F[o-sz]+8*F[o+sz]-F[o+2*sz])/(12*h);
}
__device__ __forceinline__ bool inter(int N,int ix,int iy,int iz){return ix>=2&&iy>=2&&iz>=2&&ix<N-2&&iy<N-2&&iz<N-2;}
__global__ void kickp3(R*S,int N,R h,R dt){
  int ix=blockIdx.x*blockDim.x+threadIdx.x,iy=blockIdx.y*blockDim.y+threadIdx.y,iz=blockIdx.z;
  if(ix>=N||iy>=N||!inter(N,ix,iy,iz))return;
  size_t n=(size_t)N*N*N,o=ix+(size_t)iy*N+(size_t)iz*N*N;
  R Y[5],pr[5],pi[5],dY[5],dr[5],di[5];
  for(int i=0;i<5;i++){Y[i]=S[i*n+o];pr[i]=S[(10+i)*n+o];pi[i]=S[(15+i)*n+o];}
  locV(Y,pr,pi,dY,dr,di,true);
  for(int i=0;i<5;i++){
    S[(5+i)*n+o]+=dt*(lap3(S+i*n,N,h,ix,iy,iz)-dY[i]);
    S[(20+i)*n+o]+=dt*(lap3(S+(10+i)*n,N,h,ix,iy,iz)-dr[i]);
    S[(25+i)*n+o]+=dt*(lap3(S+(15+i)*n,N,h,ix,iy,iz)-di[i]);}
}
__global__ void drift3(R*S,int N,R dt){
  size_t n=(size_t)N*N*N; size_t o=blockIdx.x*(size_t)blockDim.x+threadIdx.x;
  if(o>=n)return; int ix=o%N,iy=(o/N)%N,iz=o/((size_t)N*N);
  if(!inter(N,ix,iy,iz))return;
  for(int i=0;i<5;i++){S[i*n+o]+=dt*S[(5+i)*n+o];S[(10+i)*n+o]+=dt*S[(20+i)*n+o];S[(15+i)*n+o]+=dt*S[(25+i)*n+o];}
}
__global__ void rot3(R*S,int N,R h,R x0,R dt,R amp,R ell,R nx,R ny,R nz,R sc){
  size_t n=(size_t)N*N*N; size_t o=blockIdx.x*(size_t)blockDim.x+threadIdx.x;
  if(o>=n)return; int ix=o%N,iy=(o/N)%N,iz=o/((size_t)N*N);
  if(!inter(N,ix,iy,iz))return;
  R x=x0+ix*h,y=x0+iy*h,z=x0+iz*h; R c0=sc; // centre of the potential at (sc*n)
  R s=(x*nx+y*ny+z*nz)-c0;
  R ph=amp*ell*tanh(s/ell)*dt; R c=cos(ph),sn=sin(ph);
  for(int i=0;i<5;i++){
    R a=S[(10+i)*n+o],b=S[(15+i)*n+o]; S[(10+i)*n+o]=a*c+b*sn; S[(15+i)*n+o]=b*c-a*sn;
    a=S[(20+i)*n+o];b=S[(25+i)*n+o]; S[(20+i)*n+o]=a*c+b*sn; S[(25+i)*n+o]=b*c-a*sn;}
}
#define NQ 24
// outputs: same layout as ax.cu with z -> coordinate along n; plus q[18..20] = centroid x,y,z moments
__global__ void diag3(const R*S,int N,R h,R x0,R cx,R cy,R cz,R nx,R ny,R nz,R rw1,R rw2,const R*Ktab,int nk,R dk,R*out){
  int ix=blockIdx.x*blockDim.x+threadIdx.x,iy=blockIdx.y*blockDim.y+threadIdx.y,iz=blockIdx.z;
  R q[NQ]; for(int a=0;a<NQ;a++)q[a]=0;
  if(ix<N&&iy<N&&inter(N,ix,iy,iz)){
    size_t n=(size_t)N*N*N,o=ix+(size_t)iy*N+(size_t)iz*N*N;
    R x=x0+ix*h,y=x0+iy*h,z=x0+iz*h,dV=h*h*h/5;
    R Y[5],pr[5],pi[5],dY[5],dr[5],di[5];
    for(int i=0;i<5;i++){Y[i]=S[i*n+o];pr[i]=S[(10+i)*n+o];pi[i]=S[(15+i)*n+o];}
    R V=locV(Y,pr,pi,dY,dr,di,false);
    R ed=V,nd=0,pd=0;
    for(int i=0;i<5;i++){
      R pir=S[(5+i)*n+o],ppr=S[(20+i)*n+o],ppi=S[(25+i)*n+o];
      R a1,a2,a3; grad3(S+i*n,N,h,ix,iy,iz,&a1,&a2,&a3); ed+=pir*pir/2+(a1*a1+a2*a2+a3*a3)/2; pd-=pir*(a1*nx+a2*ny+a3*nz);
      R b1,b2,b3,c1,c2,c3; grad3(S+(10+i)*n,N,h,ix,iy,iz,&b1,&b2,&b3); grad3(S+(15+i)*n,N,h,ix,iy,iz,&c1,&c2,&c3);
      ed+=ppr*ppr+ppi*ppi+b1*b1+b2*b2+b3*b3+c1*c1+c2*c2+c3*c3;
      pd-=2*(ppr*(b1*nx+b2*ny+b3*nz)+ppi*(c1*nx+c2*ny+c3*nz));
      nd+=-2*(pr[i]*ppi-pi[i]*ppr);}
    R ed_w=ed*dV,nd_w=nd*dV,pd_w=pd*dV; R zl=x*nx+y*ny+z*nz;
    R zc=cx*nx+cy*ny+cz*nz;
    q[0]=nd_w; q[1]=nd_w*zl; q[2]=ed_w; q[3]=ed_w*zl; q[4]=pd_w;
    R d=sqrt((x-cx)*(x-cx)+(y-cy)*(y-cy)+(z-cz)*(z-cz)); R zr=zl-zc;
    if(d<rw1){q[5]=ed_w;q[6]=nd_w;q[7]=pd_w;q[8]=ed_w*zr;}
    if(d<rw2){q[9]=ed_w;q[10]=nd_w;q[11]=pd_w;q[12]=ed_w*zr;}
    R xx=d/dk; int ik=(int)xx;
    if(ik<nk-2){R f=xx-ik;R ar=0,ai=0;
      for(int i=0;i<5;i++){R K=Ktab[i*nk+ik]*(1-f)+Ktab[i*nk+ik+1]*f; ar+=K*pr[i]; ai+=K*pi[i];}
      q[13]=ar*dV;q[14]=ai*dV;}
    q[15]=nd_w*d*d; q[16]=(d<rw1)?nd_w*zr:0;
    R ps=0;for(int i=0;i<5;i++)ps+=pr[i]*pr[i]+pi[i]*pi[i]; q[17]=(d<rw1)?ps*dV:0;
    q[18]=nd_w*x;q[19]=nd_w*y;q[20]=nd_w*z;
  }
  for(int a=0;a<NQ;a++){R v=q[a];for(int off=16;off>0;off>>=1)v+=__shfl_down_sync(0xffffffff,v,off);
    if((threadIdx.x&31)==0)atomicAdd(out+a,v);}
}
struct Prof{R w,E,N,Q,dr;int np;vector<R>Y,u;};
static R lag4(const R*f,int np,R dr,R r,R*der){
  R x=r/dr;int m=(int)floor(x);if(m<1)m=1;if(m>np-3)m=np-3;R t=x-m;
  R f0=f[m-1],f1=f[m],f2=f[m+1],f3=f[m+2];
  R v=-t*(t-1)*(t-2)/6*f0+(t+1)*(t-1)*(t-2)/2*f1-(t+1)*t*(t-2)/2*f2+(t+1)*t*(t-1)/6*f3;
  if(der){R d=-(3*t*t-6*t+2)/6*f0+(3*t*t-4*t-1)/2*f1-(3*t*t-2*t-2)/2*f2+(3*t*t-1)/6*f3; *der=d/dr;}
  return v;}
static void profY(const Prof&P,int i,R r,R&y){R Rm=(P.np-1)*P.dr;R dy;
  if(r<Rm-1){y=lag4(&P.Y[i*P.np],P.np,P.dr,r,&dy);return;}
  R YR=P.Y[i*P.np+P.np-1];R c=(1-YR)*Rm;y=1-c/r;}
static void profU(const Prof&P,int i,R r,R&u){R Rm=(P.np-1)*P.dr;R du; if(r>Rm-4){u=0;return;} u=lag4(&P.u[i*P.np],P.np,P.dr,r,&du);}
int main(int argc,char**argv){
  map<string,string> kv; for(int a=1;a<argc;a++){string s=argv[a];size_t e=s.find('=');if(e!=string::npos)kv[s.substr(0,e)]=s.substr(e+1);}
  auto gd=[&](const char*k,R d){return kv.count(k)?atof(kv[k].c_str()):d;};
  string prof=kv.count("prof")?kv["prof"]:"prof1.0.bin", kick=kv.count("kick")?kv["kick"]:"none", out=kv.count("out")?kv["out"]:"run3";
  R h=gd("h",1),dt=gd("dt",.1),L=gd("L",300),T=gd("T",100),tout=gd("tout",1),tau=gd("tau",100),ell=gd("ell",200),pk=gd("pk",0),rw1=gd("rw1",60),rw2=gd("rw2",100);
  R nx=gd("nx",0),ny=gd("ny",0),nz=gd("nz",1);R nn=sqrt(nx*nx+ny*ny+nz*nz);nx/=nn;ny/=nn;nz/=nn;
  int yosh=(int)gd("yosh",1);
  Prof P;{FILE*f=fopen(prof.c_str(),"rb");if(!f)return 2;R hd[8];if(fread(hd,8,8,f)!=8)return 2;P.w=hd[0];P.E=hd[1];P.N=hd[2];P.Q=hd[3];P.dr=hd[4];P.np=(int)hd[5];
    P.Y.resize(5*P.np);P.u.resize(5*P.np);if(fread(P.Y.data(),8,5*P.np,f)!=(size_t)5*P.np||fread(P.u.data(),8,5*P.np,f)!=(size_t)5*P.np)return 2;fclose(f);}
  R Bm[25],Cm[25],Dm[25];
  for(int kk=0;kk<3;kk++){int kf=kk==0?0:kk==1?2:4;R*M=kk==0?Bm:kk==1?Cm:Dm;
    for(int i=0;i<5;i++)for(int j=0;j<5;j++){R v=0;if(i==j)v+=(4-2*cos(2*M_PI*kf*i/5.))/8;if(j==(i+1)%5)v-=1./8;if(j==(i+4)%5)v-=1./8;M[5*i+j]=v;}}
  CK(cudaMemcpyToSymbol(cB,Bm,sizeof Bm));CK(cudaMemcpyToSymbol(cC,Cm,sizeof Cm));CK(cudaMemcpyToSymbol(cD,Dm,sizeof Dm));
  int N=(int)lround(2*L/h)+1; R x0=-L; size_t n=(size_t)N*N*N;
  fprintf(stderr,"3D grid N=%d  mem=%.2f GB\n",N,NF*n*8/1e9);
  R *dS; CK(cudaMalloc(&dS,NF*n*8));
  { // initialise slice by slice on host
    vector<R> sl((size_t)NF*N*N);
    for(int iz=0;iz<N;iz++){
      for(int iy=0;iy<N;iy++)for(int ix=0;ix<N;ix++){
        R x=x0+ix*h,y=x0+iy*h,z=x0+iz*h,r=sqrt(x*x+y*y+z*z);size_t o=(size_t)iy*N+ix;
        for(int i=0;i<5;i++){R yv,u;profY(P,i,r,yv);profU(P,i,r,u);R A=u/sqrt(2.);
          sl[(size_t)i*N*N+o]=yv;sl[(size_t)(5+i)*N*N+o]=0;sl[(size_t)(10+i)*N*N+o]=A;sl[(size_t)(15+i)*N*N+o]=0;
          sl[(size_t)(20+i)*N*N+o]=0;sl[(size_t)(25+i)*N*N+o]=-P.w*A;}}
      for(int f=0;f<NF;f++)CK(cudaMemcpy(dS+(size_t)f*n+(size_t)iz*N*N,&sl[(size_t)f*N*N],(size_t)N*N*8,cudaMemcpyHostToDevice));
    }}
  R *dout,*dK;CK(cudaMalloc(&dout,NQ*8));
  int nk=2400;R dk=.05;vector<R>Kt(5*nk);for(int i=0;i<5;i++)for(int m=0;m<nk;m++){R u;profU(P,i,m*dk,u);Kt[i*nk+m]=u;}
  CK(cudaMalloc(&dK,5*nk*8));CK(cudaMemcpy(dK,Kt.data(),5*nk*8,cudaMemcpyHostToDevice));
  dim3 tb(32,4,1),gb((N+31)/32,(N+3)/4,N); int tb1=256; int gb1=(int)((n+tb1-1)/tb1);
  R Phi0=0; if(kick=="phi"){Phi0=-pk/(P.N*tau/2);fprintf(stderr,"kick phi Phi0=%.6e dir=(%g,%g,%g)\n",Phi0,nx,ny,nz);}
  R cx=0,cy=0,cz=0,t=0; long nstep=lround(T/dt),nout=max(1L,lround(tout/dt));
  FILE*fo=fopen((out+".txt").c_str(),"w");
  fprintf(fo,"# 3D prof=%s h=%g dt=%g yosh=%d kick=%s pk=%g tau=%g ell=%g dir=%g,%g,%g L=%g w=%.12f E=%.9f N=%.9f\n",prof.c_str(),h,dt,yosh,kick.c_str(),pk,tau,ell,nx,ny,nz,L,P.w,P.E,P.N);
  fprintf(fo,"# t N zN E zE P Ew1 Nw1 Pw1 zEw1 Ew2 Nw2 Pw2 zEw2 Ar Ai size zNw1 psi2w1 cx cy cz\n");
  vector<R> w; if(yosh){R w1=1/(2-cbrt(2.)),w0=-cbrt(2.)*w1;w={w1,w0,w1};}else w={1};
  auto domeas=[&](){
    R q[NQ];
    for(int pass=0;pass<2;pass++){
      CK(cudaMemset(dout,0,NQ*8));diag3<<<gb,tb>>>(dS,N,h,x0,cx,cy,cz,nx,ny,nz,rw1,rw2,dK,nk,dk,dout);
      CK(cudaMemcpy(q,dout,NQ*8,cudaMemcpyDeviceToHost));
      if(pass==0){cx=q[18]/q[0];cy=q[19]/q[0];cz=q[20]/q[0];}}
    fprintf(fo,"%.6f %.10f %.8f %.10f %.8f %.10f  %.10f %.10f %.10f %.8f  %.10f %.10f %.10f %.8f  %.12g %.12g %.8f %.8f %.10f %.8f %.8f %.8f\n",t,q[0],q[1]/q[0],q[2],q[3]/q[2],q[4],
      q[5],q[6],q[7],q[8]/q[5],q[9],q[10],q[11],q[12]/q[9],q[13],q[14],q[15]/q[0],q[16]/q[6],q[17],q[18]/q[0],q[19]/q[0],q[20]/q[0]);
    fflush(fo);};
  domeas();
  for(long st=0;st<nstep;st++){
    for(size_t wi=0;wi<w.size();wi++){
      R ds=dt*w[wi];R tm=t;
      auto phiamp=[&](R tt){return (kick=="phi"&&tt>0&&tt<tau)?Phi0*pow(sin(M_PI*tt/tau),2):0.0;};
      R a1=phiamp(tm+ds/4);if(a1!=0)rot3<<<gb1,tb1>>>(dS,N,h,x0,ds/2,a1,ell,nx,ny,nz,0.0);
      kickp3<<<gb,tb>>>(dS,N,h,ds/2);drift3<<<gb1,tb1>>>(dS,N,ds);kickp3<<<gb,tb>>>(dS,N,h,ds/2);
      R a2=phiamp(tm+3*ds/4);if(a2!=0)rot3<<<gb1,tb1>>>(dS,N,h,x0,ds/2,a2,ell,nx,ny,nz,0.0);
      t+=ds;}
    t=(st+1)*dt;
    if((st+1)%nout==0)domeas();
  }
  CK(cudaDeviceSynchronize());fclose(fo);return 0;}
