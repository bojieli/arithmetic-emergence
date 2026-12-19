// ax.cu : axisymmetric (rho,z) solver for the closed 15-field sector of the revised counter rule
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

__device__ __forceinline__ int IX(const Grid&g,int f,int k,int j){return (f*g.NZ+k)*g.NR+j;}
__device__ __forceinline__ int refl(int j){return j<0?-j-1:j;}

__device__ R lap(const R*F,const Grid&g,int j,int k){
  const R* c=F+(size_t)k*g.NR;
  R f0=c[j];
  R zz=(-F[(size_t)(k-2)*g.NR+j]+16*F[(size_t)(k-1)*g.NR+j]-30*f0+16*F[(size_t)(k+1)*g.NR+j]-F[(size_t)(k+2)*g.NR+j])/(12*g.h*g.h);
  R fm2=c[refl(j-2)],fm1=c[refl(j-1)],fp1=c[j+1],fp2=c[j+2];
  R rr=(-fm2+16*fm1-30*f0+16*fp1-fp2)/(12*g.h*g.h);
  R r1=(fm2-8*fm1+8*fp1-fp2)/(12*g.h);
  R rho=(j+.5)*g.h;
  return zz+rr+r1/rho;
}
__device__ void grad2(const R*F,const Grid&g,int j,int k,R&dr,R&dz){
  const R* c=F+(size_t)k*g.NR;
  dr=(c[refl(j-2)]-8*c[refl(j-1)]+8*c[j+1]-c[j+2])/(12*g.h);
  dz=(F[(size_t)(k-2)*g.NR+j]-8*F[(size_t)(k-1)*g.NR+j]+8*F[(size_t)(k+1)*g.NR+j]-F[(size_t)(k+2)*g.NR+j])/(12*g.h);
}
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
// p += dt*F ; piY += dt*F
__global__ void kickp(R*S,Grid g,R dt,R Sa,R sl,R szc){
  int j=blockIdx.x*blockDim.x+threadIdx.x, k=blockIdx.y*blockDim.y+threadIdx.y;
  if(j>=g.NR-2||k<2||k>=g.NZ-2)return;
  size_t n=(size_t)g.NZ*g.NR, o=(size_t)k*g.NR+j;
  R Y[5],pr[5],pi[5],dY[5],dr[5],di[5];
  for(int i=0;i<5;i++){Y[i]=S[i*n+o];pr[i]=S[(10+i)*n+o];pi[i]=S[(15+i)*n+o];}
  locV(Y,pr,pi,dY,dr,di,true);
  R Sv=(Sa!=0)?Sa*0.5*(1-tanh((g.z0+k*g.h-szc)/sl)):0;
  for(int i=0;i<5;i++){
    S[(5+i)*n+o]+=dt*(lap(S+i*n,g,j,k)-dY[i]);
    S[(20+i)*n+o]+=dt*(lap(S+(10+i)*n,g,j,k)-dr[i]-Sv*pr[i]);
    S[(25+i)*n+o]+=dt*(lap(S+(15+i)*n,g,j,k)-di[i]-Sv*pi[i]);}
}
__global__ void drift(R*S,Grid g,R dt){
  size_t n=(size_t)g.NZ*g.NR; size_t o=blockIdx.x*(size_t)blockDim.x+threadIdx.x;
  if(o>=n)return; int j=o%g.NR,k=o/g.NR;
  if(j>=g.NR-2||k<2||k>=g.NZ-2)return;
  for(int i=0;i<5;i++){S[i*n+o]+=dt*S[(5+i)*n+o];S[(10+i)*n+o]+=dt*S[(20+i)*n+o];S[(15+i)*n+o]+=dt*S[(25+i)*n+o];}
}
// Phi(z)=amp*ell*tanh((z-zc)/ell): local phase rotation e^{-i Phi dt} of psi and p
__global__ void rot(R*S,Grid g,R dt,R amp,R ell,R zc){
  size_t n=(size_t)g.NZ*g.NR; size_t o=blockIdx.x*(size_t)blockDim.x+threadIdx.x;
  if(o>=n)return; int j=o%g.NR,k=o/g.NR;
  if(j>=g.NR-2||k<2||k>=g.NZ-2)return;
  R z=g.z0+k*g.h; R ph=amp*ell*tanh((z-zc)/ell)*dt; R c=cos(ph),s=sin(ph);
  for(int i=0;i<5;i++){
    R a=S[(10+i)*n+o],b=S[(15+i)*n+o]; S[(10+i)*n+o]=a*c+b*s; S[(15+i)*n+o]=b*c-a*s;   // (a+ib)e^{-i ph}
    a=S[(20+i)*n+o];b=S[(25+i)*n+o]; S[(20+i)*n+o]=a*c+b*s; S[(25+i)*n+o]=b*c-a*s;}
}
// diagnostics. window radii rw1,rw2 around (0,zc); kernel table Ktab(5,nk) step dk for A
#define NQ 24
__global__ void diag(const R*S,Grid g,R zc,R rw1,R rw2,const R*Ktab,int nk,R dk,R*out){
  int j=blockIdx.x*blockDim.x+threadIdx.x, k=blockIdx.y*blockDim.y+threadIdx.y;
  R q[NQ]; for(int a=0;a<NQ;a++)q[a]=0;
  if(j<g.NR-2&&k>=2&&k<g.NZ-2){
    size_t n=(size_t)g.NZ*g.NR,o=(size_t)k*g.NR+j;
    R rho=(j+.5)*g.h,z=g.z0+k*g.h,dV=2*M_PI*rho*g.h*g.h/5;  /* mean over the 5 x-residues, as in solve406 */
    R Y[5],pr[5],pi[5],dY[5],dr[5],di[5];
    for(int i=0;i<5;i++){Y[i]=S[i*n+o];pr[i]=S[(10+i)*n+o];pi[i]=S[(15+i)*n+o];}
    R V=locV(Y,pr,pi,dY,dr,di,false);
    R ed=V,nd=0,pd=0;
    for(int i=0;i<5;i++){
      R a,b;
      R pir=S[(5+i)*n+o],ppr=S[(20+i)*n+o],ppi=S[(25+i)*n+o];
      grad2(S+i*n,g,j,k,a,b); ed+=pir*pir/2+(a*a+b*b)/2; pd-=pir*b;
      R ar,az,br,bz;
      grad2(S+(10+i)*n,g,j,k,ar,az); grad2(S+(15+i)*n,g,j,k,br,bz);
      ed+=ppr*ppr+ppi*ppi+ar*ar+az*az+br*br+bz*bz;
      pd-=2*(ppr*az+ppi*bz);
      nd+=-2*(pr[i]*ppi-pi[i]*ppr);   // rho_N = -2 Im(conj(psi) p)
    }
    R ed_w=ed*dV,nd_w=nd*dV,pd_w=pd*dV;
    q[0]=nd_w; q[1]=nd_w*z; q[2]=ed_w; q[3]=ed_w*z; q[4]=pd_w;
    R d=sqrt(rho*rho+(z-zc)*(z-zc));
    if(d<rw1){q[5]=ed_w;q[6]=nd_w;q[7]=pd_w;q[8]=ed_w*(z-zc);}
    if(d<rw2){q[9]=ed_w;q[10]=nd_w;q[11]=pd_w;q[12]=ed_w*(z-zc);}
    // overlap with rest kernel
    R x=d/dk; int ik=(int)x;
    if(ik<nk-2){R f=x-ik; R ar=0,ai=0;
      for(int i=0;i<5;i++){R K=Ktab[i*nk+ik]*(1-f)+Ktab[i*nk+ik+1]*f; ar+=K*pr[i]; ai+=K*pi[i];}
      q[13]=ar*dV; q[14]=ai*dV;}
    // charge-weighted z^2 about zc (size) and Y at core
    q[15]=nd_w*(z-zc)*(z-zc)+nd_w*rho*rho;
    q[16]=(d<rw1)?nd_w*(z-zc):0;
    // sum |psi|^2 in window1 and sum Y-1 weighted (tail diag)
    R ps=0; for(int i=0;i<5;i++)ps+=pr[i]*pr[i]+pi[i]*pi[i];
    q[17]=(d<rw1)?ps*dV:0;
  }
  for(int a=0;a<NQ;a++){R v=q[a];for(int off=16;off>0;off>>=1)v+=__shfl_down_sync(0xffffffff,v,off);
    if((threadIdx.x&31)==0&&(threadIdx.y==0||true))atomicAdd(out+a,v);}
}

// ---------------- host ----------------
struct Prof{R w,E,N,Q,dr;int np;vector<R>Y,u;}; // Y[i*np+m], u[i*np+m]
static R lag4(const R*f,int np,R dr,R r,R*der){
  R x=r/dr;int m=(int)floor(x);if(m<1)m=1;if(m>np-3)m=np-3;R t=x-m; // points m-1..m+2
  R f0=f[m-1],f1=f[m],f2=f[m+1],f3=f[m+2];
  R v=-t*(t-1)*(t-2)/6*f0+(t+1)*(t-1)*(t-2)/2*f1-(t+1)*t*(t-2)/2*f2+(t+1)*t*(t-1)/6*f3;
  if(der){R d=-(3*t*t-6*t+2)/6*f0+(3*t*t-4*t-1)/2*f1-(3*t*t-2*t-2)/2*f2+(3*t*t-1)/6*f3; *der=d/dr;}
  return v;}
static void profY(const Prof&P,int i,R r,R&y,R&dy){
  R Rm=(P.np-1)*P.dr;
  if(r<Rm-1){y=lag4(&P.Y[i*P.np],P.np,P.dr,r,&dy);return;}
  R YR=P.Y[i*P.np+P.np-1]; R c=(1-YR)*Rm; y=1-c/r; dy=c/(r*r);}
static void profU(const Prof&P,int i,R r,R&u,R&du){
  R Rm=(P.np-1)*P.dr; if(r>Rm-4){u=0;du=0;return;}
  u=lag4(&P.u[i*P.np],P.np,P.dr,r,&du);}
int main(int argc,char**argv){
  map<string,string> kv; for(int a=1;a<argc;a++){string s=argv[a];size_t e=s.find('=');if(e!=string::npos)kv[s.substr(0,e)]=s.substr(e+1);}
  auto gd=[&](const char*k,R d){return kv.count(k)?atof(kv[k].c_str()):d;};
  string prof=kv.count("prof")?kv["prof"]:"prof1.00.bin", kick=kv.count("kick")?kv["kick"]:"none", out=kv.count("out")?kv["out"]:"run";
  R h=gd("h",.5),dt=gd("dt",.1),rhomax=gd("rhomax",320),zlo=gd("zlo",-320),zhi=gd("zhi",320),zc0=gd("zc0",0),T=gd("T",100),tout=gd("tout",.5);
  R tau=gd("tau",100),ell=gd("ell",200),pk=gd("pk",0),vb=gd("boost",0),rw1=gd("rw1",60),rw2=gd("rw2",100);
  int yosh=(int)gd("yosh",0); R tsnap=gd("tsnap",-1); R snapr=gd("snapr",100);
  // packet params
  R peps=gd("peps",0),pkk=gd("pk_k",0.3),pzp=gd("pzp",-100),psig=gd("psig",15);
  // read profile
  Prof P; {FILE*f=fopen(prof.c_str(),"rb");if(!f){fprintf(stderr,"no prof\n");return 2;}
    R hd[8];if(fread(hd,8,8,f)!=8)return 2;P.w=hd[0];P.E=hd[1];P.N=hd[2];P.Q=hd[3];P.dr=hd[4];P.np=(int)hd[5];
    P.Y.resize(5*P.np);P.u.resize(5*P.np);if(fread(P.Y.data(),8,5*P.np,f)!=(size_t)5*P.np||fread(P.u.data(),8,5*P.np,f)!=(size_t)5*P.np)return 2;fclose(f);}
  // matrices
  R Bm[25],Cm[25],Dm[25];
  for(int kk=0;kk<3;kk++){int kf=kk==0?0:kk==1?2:4;R*M=kk==0?Bm:kk==1?Cm:Dm;
    for(int i=0;i<5;i++)for(int j=0;j<5;j++){R v=0;if(i==j)v+=(4-2*cos(2*M_PI*kf*i/5.))/8;if(j==(i+1)%5)v-=1./8;if(j==(i+4)%5)v-=1./8;M[5*i+j]=v;}}
  CK(cudaMemcpyToSymbol(cB,Bm,sizeof Bm));CK(cudaMemcpyToSymbol(cC,Cm,sizeof Cm));CK(cudaMemcpyToSymbol(cD,Dm,sizeof Dm));
  Grid g; g.h=h; g.NR=(int)lround(rhomax/h)+2; g.NZ=(int)lround((zhi-zlo)/h)+1; g.z0=zlo;
  size_t n=(size_t)g.NR*g.NZ;
  fprintf(stderr,"grid NR=%d NZ=%d  mem=%.2f GB  rest w=%.10f E=%.8f N=%.8f\n",g.NR,g.NZ,NF*n*8/1e9,P.w,P.E,P.N);
  vector<R> S(NF*n,0.0);
  R gam=1/sqrt(1-vb*vb);
  for(int k=0;k<g.NZ;k++)for(int j=0;j<g.NR;j++){
    R rho=(j+.5)*h,z=g.z0+k*h-zc0; size_t o=(size_t)k*g.NR+j;
    R zp=gam*z; R r=sqrt(rho*rho+zp*zp); R rl=sqrt(rho*rho+z*z);
    for(int i=0;i<5;i++){
      R y,dy;profY(P,i,vb==0?rl:r,y,dy);
      R yz=(vb==0?(rl>0?z/rl:0):(r>0?zp/r:0));
      S[(size_t)i*n+o]=y;
      if(vb!=0)S[(size_t)(5+i)*n+o]=-gam*vb*dy*yz;   // Ydot = -gam v dY/dz'
      R u,du;profU(P,i,vb==0?rl:r,u,du); R A=u/sqrt(2.),dA=du/sqrt(2.)*(vb==0?(rl>0?z/rl:0):(r>0?zp/r:0));
      R ph=P.w*gam*vb*(g.z0+k*h-zc0);  // e^{+i w gam v z}
      R c=cos(ph),s=sin(ph);
      R pr_=A*c,pi_=A*s; // psi at t=0 (phase 0 at origin)
      R vpr=-gam*vb*dA,vpi=-P.w*gam*A; // (-gam v A' - i w gam A)
      S[(size_t)(10+i)*n+o]=pr_; S[(size_t)(15+i)*n+o]=pi_;
      S[(size_t)(20+i)*n+o]=vpr*c-vpi*s; S[(size_t)(25+i)*n+o]=vpr*s+vpi*c;
      if(vb==0){S[(size_t)(20+i)*n+o]=P.w*pi_*1; S[(size_t)(25+i)*n+o]=-P.w*pr_;} // p=-i w psi
    }}
  // optional charged packet from the left (free linear wave, polarization = lowest eigenvector of C)
  if(peps!=0){
    // eigenvector of C (lowest) by power iteration on shifted matrix
    R x[5]={1,1,1,1,1};R sh=2;for(int it=0;it<2000;it++){R y[5];for(int i=0;i<5;i++){y[i]=sh*x[i];for(int j=0;j<5;j++)y[i]-=Cm[5*i+j]*x[j];}R nn=0;for(int i=0;i<5;i++)nn+=y[i]*y[i];nn=sqrt(nn);for(int i=0;i<5;i++)x[i]=y[i]/nn;}
    R m2=0;for(int i=0;i<5;i++)for(int j=0;j<5;j++)m2+=x[i]*Cm[5*i+j]*x[j];
    R Om=sqrt(m2+pkk*pkk),vg=pkk/Om;fprintf(stderr,"packet m=%.8f Omega=%.6f vg=%.4f vec %.4f %.4f %.4f %.4f %.4f\n",sqrt(m2),Om,vg,x[0],x[1],x[2],x[3],x[4]);
    R Np=0;
    for(int k=0;k<g.NZ;k++)for(int j=0;j<g.NR;j++){
      R rho=(j+.5)*h,z=g.z0+k*h; size_t o=(size_t)k*g.NR+j;R dz=z-pzp;
      R G=exp(-(rho*rho+dz*dz)/(2*psig*psig)), dG=-dz/(psig*psig)*G;
      R c=cos(pkk*z),s=sin(pkk*z);
      for(int i=0;i<5;i++){R a=peps*x[i]*G,da=peps*x[i]*dG;
        S[(size_t)(10+i)*n+o]+=a*c; S[(size_t)(15+i)*n+o]+=a*s;
        // psidot = -i Om psi - vg dpsi/dz (envelope moves)  ; dpsi/dz=(da + i k a) e^{ikz}
        R vr=-vg*da, vi=-Om*a-vg*pkk*a;  // (-vg da - i(Om + vg k) a)... complex w/o phase: re=-vg*da, im=-Om*a... see below
        // exact: psidot = [-vg da - i vg k a - i Om a] e^{ikz}; note -i vg k a - i Om a -> im = -(Om+vg k)a? sign: psi_t=-i(Om)psi - vg psi_z, psi_z=(da+ik a)e^{ikz} => -vg da - i vg k a ... but wave phase kz-Om t gives psi_t=-iOm psi; envelope: e^{ik z}: psi_z includes ik a => -vg*i*k*a
        // for a pure wave e^{i(kz-Om t)} the envelope shift is already accounted: use psi_t = -i Om psi - vg*da e^{ikz}
        vr=-vg*da; vi=-Om*a;
        S[(size_t)(20+i)*n+o]+=vr*c-vi*s; S[(size_t)(25+i)*n+o]+=vr*s+vi*c;}
      if(true){R a2=0;for(int i=0;i<5;i++)a2+=pow(peps*x[i]*G,2);Np+=2*Om*a2*2*M_PI*rho*h*h/5;}}
    fprintf(stderr,"packet charge N_p=%.6f  energy~%.6f  mom~%.6f\n",Np,Np*Om,Np*pkk);
  }
  R *dS,*dout,*dK;CK(cudaMalloc(&dS,NF*n*8));CK(cudaMemcpy(dS,S.data(),NF*n*8,cudaMemcpyHostToDevice));
  CK(cudaMalloc(&dout,NQ*8));
  // kernel table: rest profile u_i(r), step dk=.05 up to 120
  int nk=2400;R dk=.05;vector<R>Kt(5*nk);for(int i=0;i<5;i++)for(int m=0;m<nk;m++){R u,du;profU(P,i,m*dk,u,du);Kt[i*nk+m]=u;}
  CK(cudaMalloc(&dK,5*nk*8));CK(cudaMemcpy(dK,Kt.data(),5*nk*8,cudaMemcpyHostToDevice));
  dim3 tb(32,4),gb((g.NR+31)/32,(g.NZ+3)/4); int tb1=256; int gb1=(int)((n+tb1-1)/tb1);
  R Ntot=P.N; R Phi0=0; if(kick=="phi"){ Phi0=-pk/(Ntot*tau/2); fprintf(stderr,"kick phi: Phi0=%.6e tau=%g ell=%g target p=%g\n",Phi0,tau,ell,pk);}
  R S0=0; if(kick=="scal"){S0=4*ell*pk/((P.N/(2*P.w))*tau); fprintf(stderr,"kick scal: S0=%.6e tau=%g ell=%g target p=%g\n",S0,tau,ell,pk);}
  R zcur=zc0; R t=0; long nstep=lround(T/dt); long nout=max(1L,lround(tout/dt));
  FILE*fo=fopen((out+".txt").c_str(),"w");
  fprintf(fo,"# prof=%s h=%g dt=%g yosh=%d kick=%s pk=%g tau=%g ell=%g boost=%g rw1=%g rw2=%g w=%.12f E=%.9f N=%.9f\n",prof.c_str(),h,dt,yosh,kick.c_str(),pk,tau,ell,vb,rw1,rw2,P.w,P.E,P.N);
  fprintf(fo,"# t N zN E zE P  Ew1 Nw1 Pw1 zEw1  Ew2 Nw2 Pw2 zEw2  Ar Ai  size zNw1 psi2w1\n");
  vector<R> w; if(yosh){R w1=1/(2-cbrt(2.)),w0=-cbrt(2.)*w1;w={w1,w0,w1};}else w={1};
  auto domeas=[&](){
    CK(cudaMemset(dout,0,NQ*8)); diag<<<gb,tb>>>(dS,g,zcur,rw1,rw2,dK,nk,dk,dout);
    R q[NQ];CK(cudaMemcpy(q,dout,NQ*8,cudaMemcpyDeviceToHost));
    R zN=q[1]/q[0];
    // second pass centered on charge centroid
    zcur=zN; CK(cudaMemset(dout,0,NQ*8)); diag<<<gb,tb>>>(dS,g,zcur,rw1,rw2,dK,nk,dk,dout);
    CK(cudaMemcpy(q,dout,NQ*8,cudaMemcpyDeviceToHost));
    fprintf(fo,"%.6f %.10f %.8f %.10f %.8f %.10f  %.10f %.10f %.10f %.8f  %.10f %.10f %.10f %.8f  %.12g %.12g %.8f %.8f %.10f\n",t,q[0],zN,q[2],q[3]/q[2],q[4],
      q[5],q[6],q[7],q[8]/q[5],q[9],q[10],q[11],q[12]/q[9],q[13],q[14],q[15]/q[0],q[16]/q[6],q[17]);
    fflush(fo);};
  auto dump=[&](const char*tag){
    CK(cudaMemcpy(S.data(),dS,NF*n*8,cudaMemcpyDeviceToHost));
    int k0=max(2,(int)lround((zcur-snapr-g.z0)/h)),k1=min(g.NZ-3,(int)lround((zcur+snapr-g.z0)/h)); int j1=min(g.NR-3,(int)lround(snapr/h));
    FILE*f=fopen((out+"."+tag+".snap").c_str(),"wb");int hdr[4]={k0,k1,j1,NF};R hr[4]={h,g.z0,t,zcur};fwrite(hdr,4,4,f);fwrite(hr,8,4,f);
    for(int fi=0;fi<NF;fi++)for(int k=k0;k<=k1;k++)fwrite(&S[(size_t)fi*n+(size_t)k*g.NR],8,j1+1,f);fclose(f);};
  domeas();
  bool snapped=false;
  for(long st=0;st<nstep;st++){
    for(size_t wi=0;wi<w.size();wi++){
      R ds=dt*w[wi]; R tm=t; // time at start of substep (accumulate within)
      auto sam=[&](R tt){return (kick=="scal"&&tt>0&&tt<tau)?S0*pow(sin(M_PI*tt/tau),2):0.0;};
      auto phiamp=[&](R tt){return (kick=="phi"&&tt>0&&tt<tau)?Phi0*pow(sin(M_PI*tt/tau),2):0.0;};
      R a1=phiamp(tm+ds/4);if(a1!=0)rot<<<gb1,tb1>>>(dS,g,ds/2,a1,ell,zc0);
      kickp<<<gb,tb>>>(dS,g,ds/2,sam(tm+ds/4),ell,zc0); drift<<<gb1,tb1>>>(dS,g,ds); kickp<<<gb,tb>>>(dS,g,ds/2,sam(tm+3*ds/4),ell,zc0);
      R a2=phiamp(tm+3*ds/4);if(a2!=0)rot<<<gb1,tb1>>>(dS,g,ds/2,a2,ell,zc0);
      t+=ds;
    }
    t=(st+1)*dt;
    if((st+1)%nout==0){domeas(); if(!snapped&&tsnap>=0&&t>=tsnap){dump("mid");snapped=true;}}
  }
  CK(cudaDeviceSynchronize());
  dump("end");
  fclose(fo);
  return 0;
}
