#include <string>
#include <cuda_runtime.h>
#include <cstdio>
#include <vector>
#include <cstdlib>
#include <cmath>
#include <ctime>
#include <cassert>
#include <chrono>
#include <algorithm>
using namespace std;
#ifdef FP64
using T=double;
#else
using T=float;
#endif
#define CK(x) do{cudaError_t r=(x);if(r!=cudaSuccess){fprintf(stderr,"%s error line %d\n",cudaGetErrorString(r),__LINE__);exit(3);}}while(0)
__constant__ double dprof[9];
__constant__ double cs[5]={1.,.30901699437494745,-.8090169943749473,-.8090169943749473,.30901699437494745};
__constant__ double sn[5]={0.,.9510565162951535,.5877852522924732,-.5877852522924732,-.9510565162951535};
__device__ inline T Hexp(T x){
#ifdef FP64
 return exp(x);
#else
 return __expf(x);
#endif
}
__device__ inline T HT(T x){
#ifdef FP64
 return tanh(x);
#else
 return tanhf(x);
#endif
}
__device__ inline T C(T x){T t=HT(x);return Hexp(t+T(.5)*t*t);}
__device__ inline T V(T x){return Hexp(T(.5)*HT(4*HT(x)));}
__device__ inline int idx(int x,int y,int z,int w,int N){return (((x*N+y)*5+z)*N+w);}
__device__ inline int wrap(int x,int n){return x<0?x+n:(x>=n?x-n:x);}
__device__ inline double psi(double r,const double *profile){
 double a=r*100;int i=int(a);return i+1>=int(dprof[8])?0:profile[i]+(profile[i+1]-profile[i])*(a-i);
}
__global__ void init(T*q,T*p,T*v,T*b,T*qq,T*vv,double*pr,int N,int R,T fac,T amp,int free_mode,int bc,T seed,double K,double ratio){
 int r=blockIdx.x/(1+(N-1)/blockDim.x),w=(blockIdx.x%(1+(N-1)/blockDim.x))*blockDim.x+threadIdx.x;
 if(w>=N)return;
 int z=r%5,y=r/5%N,x=r/(5*N),i=r*N+w;
 int dx=x-N/2,dy=y-N/2,dw=w-N/2;
 double rr=sqrt(double(dx*dx+dy*dy+dw*dw)),m=dprof[0];
 double U=psi(rr,pr),s=(rr*100+1<int(dprof[8]))?psi(rr,pr+int(dprof[8])):-m*dprof[1]/(4*M_PI*rr);
 if(bc==2){double k=fmin(1.,fmax(0.,(rr-(N*.5-R))/R));s*=.5*(1+cos(M_PI*k));}
 double a=amp*U*sqrt(10/m)*dprof[3+x%5];
 double ang=dw*K;
 double qr=a*(cs[(2*z)%5]*cos(ang)-sn[(2*z)%5]*sin(ang)),qi=a*(sn[(2*z)%5]*cos(ang)+cs[(2*z)%5]*sin(ang));
 T t=seed*s+qr;
 q[i]=qq[i]=t;p[i]=m*ratio*qi;v[i]=vv[i]=free_mode?t:t+T(.5)*t*t;
 b[i]=0;
}
template<int J>__device__ __forceinline__ T sum6(const T*q,int x,int y,int z,int w,int N,int i){
 constexpr int k=(J%5);
 int l=(k*(x%5))%5;
 int xp=wrap(x+J,N),xm=wrap(x-J,N),yp=wrap(y+J,N),ym=wrap(y-J,N);
 int zp=wrap(z+l,5),zm=wrap(z-l,5);
 return q[idx(xp,y,z,w,N)]+q[idx(xm,y,z,w,N)]+q[idx(x,yp,zp,w,N)]+q[idx(x,ym,zm,w,N)]+q[i-w+wrap(w+J,N)]+q[i-w+wrap(w-J,N)];
}
__device__ __forceinline__ T lap(const T*q,int x,int y,int z,int w,int N,int i){
 return (T(6)*q[i]-(T(73920)*sum6<1>(q,x,y,z,w,N,i)+T(13860)*sum6<4>(q,x,y,z,w,N,i)-T(9240)*sum6<6>(q,x,y,z,w,N,i)-T(2464)*sum6<9>(q,x,y,z,w,N,i)+T(2016)*sum6<11>(q,x,y,z,w,N,i)+T(264)*sum6<14>(q,x,y,z,w,N,i)-T(231)*sum6<16>(q,x,y,z,w,N,i))/T(78125))/T(8);
}
struct Rows{T f,b;};
__device__ __forceinline__ Rows rows(const T*q,const T*v,int i,int x,int y,int w,int N){
 T a=q[i],g=1,sum=0,grad=0;
 #pragma unroll
 for(int j=0;j<3;j++){
  int b=j==0?x:j==1?y:w,d=j==0?5*N*N:j==1?5*N:1;
  int s=i+(wrap(b+5,N)-b)*d,t=i+(wrap(b-5,N)-b)*d;
  T plus=q[s],minus=q[t],vp=1,vm=1;
  T c=a*2-plus-minus;
  sum+=(plus-a)*(plus-a)*T(.04)+c*c/T(300);
  grad+=((a-minus)*vm+(a-plus)*g)*T(.04)+(T(2)*g*c-vp*(2*plus-a-q[i+(wrap(b+10,N)-b)*d])-vm*(2*minus-a-q[i+(wrap(b-10,N)-b)*d]))/T(300);
 }
 return {grad,sum};
}
__global__ void project(T*q,T*v,int N,T c,T*D){
 int id=blockIdx.x*blockDim.x+threadIdx.x;
 if(id>=N*N*N)return;
 int i=(id/N)*5*N+id%N;
 T S=0,V=0;
 T re[2]={},im[2]={};
 #pragma unroll
 for(int k=0;k<2;k++){
   for(int z=0;z<5;z++){T a=q[i+z*N]*T(.2);int t=(k+1)*z%5;re[k]+=a*T(cs[t]);im[k]-=a*T(sn[t]);}
 }
 for(int z=0;z<5;z++){
    T d=0;
    for(int k=0;k<2;k++){int t=2*(k+1)*z%5;d+=2*((re[k]*re[k]-im[k]*im[k])*T(cs[t])-2*re[k]*im[k]*T(sn[t]));}
    D[i+z*N]=d;
 }
 for(int j=0;j<5;j++)S+=q[i+j*N]*T(.2);
 for(int j=0;j<5;j++){T h=q[i+j*N]-S;V+=h*h*T(.2);}
 for(int j=0;j<5;j++){
    T a=q[i+j*N],h=a-S;
    v[i+j*N]=a+T(.5)*a*a-T(.5)*c*(h*h-V);
 }
}
__global__ void applyM(T*v,T*l,int N){
 int r=blockIdx.x/(1+(N-1)/blockDim.x),w=(blockIdx.x%(1+(N-1)/blockDim.x))*blockDim.x+threadIdx.x;
 if(w>=N)return;
 int z=r%5,y=r/5%N,x=r/(5*N),i=r*N+w;
 l[i]=lap(v,x,y,z,w,N,i);
}
template<bool save>__global__ void advance(T*q,T*p,T*v,T*qq,T*pp,T*l,T*loss,T*en,int N,T ro,T width,T damp,T dt,int first,int bc,T c,T*D,T*MD,T gain){
 int id=blockIdx.x*blockDim.x+threadIdx.x;
 if(id>=N*N*N)return;
 int w=id%N,y=id/N%N,x=id/N/N,i=(id/N)*5*N+w;
 int dx=x-N/2,dy=y-N/2,dw=w-N/2;
 T rad=sqrtf(float(dx*dx+dy*dy+dw*dw));
 bool fixed=bc==1 && rad>=ro;
 if(!save&&fixed)return;
 T S=0,L=0,C=0;
 T extra[5]={};
 #pragma unroll
 for(int k=1;k<=2;k++){
    T a=0,b=0,e=0,f=0;
    for(int z=0;z<5;z++){
        T u=q[i+z*N]*T(.2),v2=MD[i+z*N]*T(.2);
        int t=k*z%5,h=2*t%5;
        a+=u*T(cs[t]); b-=u*T(sn[t]); e+=v2*T(cs[h]); f-=v2*T(sn[h]);
    }
    for(int z=0;z<5;z++){int t=k*z%5;extra[z]+=(a*e+b*f)*T(cs[t])-(a*f-b*e)*T(sn[t]);}
 }
 for(int j=0;j<5;j++){S+=T(.2)*q[i+j*N];L+=T(.2)*l[i+j*N];}
 for(int j=0;j<5;j++)C+=T(.2)*(q[i+j*N]-S)*(l[i+j*N]-L);
 for(int j=0;j<5;j++,i+=N){
 T a=q[i],g=v[i],u=p[i],lambda=l[i];
 Rows G=rows(q,v,i,x,y,w,N);
 T f=(1+a)*lambda+G.f-c*((a-S)*(lambda-L)-C)+gain*extra[j];
 T shift=1;
 T t=bc==1?max(T(0),(rad-ro+width)/width):T(0);
 T sigma=damp*t*t;
 T delta=dt*(first?T(.5):T(1.));
 T pu=fixed?0:((1-T(.5)*delta*sigma)*u-delta*shift*f)/(1+T(.5)*delta*sigma);
 T pavg=first?u:T(.5)*(u+pu);
 if(save) en[i]=T(.5)*(pavg*pavg+g*lambda+G.b)+gain*T(.125)*D[i]*MD[i];
 if(fixed){pp[i]=0;continue;}
 if(sigma>0&&!first)loss[i]+=dt*sigma*pavg*pavg;
 T out=a+dt*pu;
 qq[i]=out;pp[i]=pu;}
}
constexpr int NS=64;
__device__ double Fpt(double a){
 // 5-point Gauss quadrature of exp(-tanh(q)-.5tanh(q)^2) on [0,a]
 const double x[5]={.046910077030668,.230765344947158,.5,.769234655052842,.953089922969332};
 const double y[5]={.118463442528095,.239314335249683,.284444444444444,.239314335249683,.118463442528095};
 double f=0;
 #pragma unroll
 for(int i=0;i<5;i++){
  double t=tanh(a*x[i]);f+=y[i]*exp(-t-.5*t*t);
 }
 return a*f;
}
struct Stat{double u[NS];};
__global__ void measure(const T*q,const T*p,const T*pp,const T*en,const T*loss,const double*pr,Stat*buf,int N,int R,int first,int free_mode,int side,double center,double K){
 constexpr int bs=128;
 int j=blockIdx.x*bs+threadIdx.x;
 double m=dprof[0];
 Stat a={};
 if(j<(side?side*side*side:N*N*N)){
  int x=j/(N*N),y=(j/N)%N,w=j%N;
  if(side){
   x=N/2+j/(side*side)-side/2;y=N/2+(j/side)%side-side/2;
   w=N/2+j%side-side/2+int(round(center));
  }
  if(x>=0 && y>=0 && w>=0 && x<N && y<N && w<N){
  double cr=0,ci=0,cs2=0,ct=0,cv=0;
  double re=0,im=0,pe=0,pm=0,br=0,bi=0,ur=0,ui=0,av=0,ap=0,energy=0,out=0;
  int dx=x-N/2,dy=y-N/2,dw=w-N/2;
  double delta=dw-center,r2=dx*dx+dy*dy+delta*delta,r=sqrt(r2);
  for(int z=0;z<5;z++){
   int i=idx(x,y,z,w,N);
   double h=q[i]*.2,v=(first?p[i]:.5*(p[i]+pp[i]))*.2;
   av+=h;ap+=v;
   double Q=h; if(q[i]<=-1)a.u[26]+=1;if(q[i]>.65)a.u[27]+=1;
   cr+=Q*cs[(2*z)%5];ci-=Q*sn[(2*z)%5];cs2+=Q*cs[(4*z)%5];ct-=Q*sn[(4*z)%5];cv+=Q;
   re+=h*cs[(2*z)%5];im-=h*sn[(2*z)%5];pe+=v*cs[(2*z)%5];pm-=v*sn[(2*z)%5];
   br+=h*cs[(4*z)%5];bi-=h*sn[(4*z)%5];ur+=v*cs[(4*z)%5];ui-=v*sn[(4*z)%5];
   energy+=en[i]*.2;out+=loss[i]*.2;
  }
  double A=m*(re*re+im*im)+(pe*pe+pm*pm)/m;
  double B=m*(br*br+bi*bi)+(ur*ur+ui*ui)/m;
  double J=2*(im*pe-re*pm);
  double phi=psi(r,pr)*sqrt(5/(2*m))*dprof[3+x%5];
  a.u[0]=A;a.u[1]=B;a.u[2]=J;a.u[3]=2*(bi*ur-br*ui);a.u[4]=r2*A;
  a.u[5]=r<=R?A:0;a.u[6]=r<=2*R?A:0;a.u[7]=r<=3*R?A:0;
  a.u[8]=r<=2*R?J:0;a.u[9]=r<=2*R?B:0;
  a.u[10]=energy;a.u[11]=out;
  a.u[12]=av;a.u[13]=ap;a.u[14]=ap*ap*.5;
  a.u[15]=r==0?av:0;a.u[16]=r==0?ap:0;
  a.u[17]=phi*(m*re-pm);a.u[18]=phi*(m*im+pe);
  a.u[19]=av*phi*phi*2*m;a.u[20]=r<=R?energy:0;
  a.u[21]=A*dx*dx;a.u[22]=A*dy*dy;a.u[23]=A*dw*dw;
  a.u[24]=r<=R/2.?A:0;a.u[25]=r<=R/4.?A:0;
  double om=free_mode?m:m*fmax(1.e-6,abs(1+av));
  double ac=om*(cr*cr+ci*ci)+(pe*pe+pm*pm)/om;
  double bc=2*om*(cs2*cs2+ct*ct)+(ur*ur+ui*ui)/(2*om);
  double u1=2*(ci*pe-cr*pm),u2=2*(ct*ur-cs2*ui);
  double wt=ac+2*bc,rot=u1+2*u2;
  a.u[30]=ac;a.u[31]=bc;a.u[32]=u1;a.u[33]=u2;
  a.u[34]=r<=R?ac:0;a.u[35]=r<=2*R?ac:0;
  a.u[36]=r<=R?wt:0;a.u[37]=r<=2*R?wt:0;
  a.u[38]=r<=R?rot:0;a.u[39]=r<=2*R?rot:0;
  a.u[40]=r2*wt;a.u[41]=r2*ac;a.u[42]=r>3*R?bc:0;
  a.u[43]=cv;a.u[44]=r==0?cv:0;a.u[45]=r==0?re:0;
  a.u[46]=r==0?im:0;a.u[47]=r==0?br:0;a.u[48]=r==0?bi:0;
  a.u[49]=r==0?pe:0;a.u[50]=r==0?pm:0;
  a.u[51]=r<=2*R?av:0;a.u[52]=r<=2*R?cv:0;
  a.u[53]=r==0?cr:0;a.u[54]=r==0?ci:0;
  a.u[55]=r==0?cs2:0;a.u[56]=r==0?ct:0;
  a.u[57]=ac*dx;a.u[58]=ac*dy;a.u[59]=ac*dw;a.u[60]=ac*dw*dw;
  a.u[61]=wt*dw;a.u[62]=energy*dw;a.u[63]=u1*dw;
  if(side){
   double rw=R/3.,H=exp(-.5*r2/(rw*rw))*dprof[3+x%5];
   double X=m*cr-pm,Y=m*ci+pe;double co=cos(K*delta),si=sin(K*delta);
   double mask=(dx==0&&dy==0)?fmax(0.,1-abs(delta)):0.;
   a.u[0]=r<=R?ac:0;a.u[1]=r<=2*R?ac:0;
   a.u[2]=r<=R?energy:0;a.u[3]=r<=2*R?energy:0;
   a.u[4]=H*X;a.u[5]=H*Y;
   a.u[6]=H*(X*co+Y*si);a.u[7]=H*(Y*co-X*si);
   a.u[8]=mask*X;a.u[9]=mask*Y;
   a.u[10]=mask*av;a.u[11]=mask*ac;
   a.u[12]=r<=2*R?(dw-center)*ac:0;
   a.u[13]=r<=2*R?r2*ac:0;
   a.u[14]=H*sqrt(X*X+Y*Y);
   a.u[15]=r<=2*R?ac*delta*delta:0;
   a.u[16]=r<=2*R?bc:0;
  }
  a.u[28]=r<=2*R?ap*ap*.5:0;a.u[29]=r<=2*R?energy:0;
 }}
 __shared__ double sh[NS][4];
 for(int l=0;l<NS;l++){
  double v=a.u[l];for(int t=16;t;t/=2)v+=__shfl_down_sync(0xffffffff,v,t);
  if((threadIdx.x%32)==0)sh[l][threadIdx.x/32]=v;
 }
 __syncthreads();
 if(threadIdx.x<NS){int l=threadIdx.x;buf[blockIdx.x].u[l]=sh[l][0]+sh[l][1]+sh[l][2]+sh[l][3];}
}
__global__ void reduce(Stat*b,int n,Stat*ans){
 int l=threadIdx.x;
 if(l<NS){
  double a=0;for(int j=blockIdx.x;j<n;j+=gridDim.x)a+=b[j].u[l];
  ans[blockIdx.x].u[l]=a;
 }
}
template<class U>U*alloc(size_t n){U*a;CK(cudaMalloc(&a,n*sizeof(U)));return a;}
int main(int argc,char**argv){
 int N=atoi(argv[1]),R=atoi(argv[2]);T dt=atof(argv[3]),Tmax=atof(argv[4]),period=atof(argv[5]);
 int bc=atoi(argv[6]),lin=atoi(argv[7]);T amp=atof(argv[8]),seed=atof(argv[9]),damp=atof(argv[10]),width=atof(argv[11]);
 assert(N%10==0&&N<740&&N>40);
 FILE*fp=fopen(("profile"+to_string(R)+".bin").c_str(),"rb");if(!fp)return 1;
 double params[9];if(fread(params,sizeof(double),9,fp)!=9)return 1;
 vector<double> data(2*int(params[8]));if(fread(data.data(),8,data.size(),fp)!=data.size())return 1;fclose(fp);
 CK(cudaMemcpyToSymbol(dprof,params,9*sizeof(double)));
 auto pr=alloc<double>(data.size());CK(cudaMemcpy(pr,data.data(),8*data.size(),cudaMemcpyHostToDevice));
 size_t n=size_t(N)*N*N*5,nb=(n/5+127)/128;
 auto q=alloc<T>(n),p=alloc<T>(n),v=alloc<T>(n),qq=alloc<T>(n),pp=alloc<T>(n),vv=alloc<T>(n),b=alloc<T>(n),e=alloc<T>(n);
 T *D=alloc<T>(n),*MD=alloc<T>(n);T gain=atof(argv[16]);
 auto buf=alloc<Stat>(nb),tmp=alloc<Stat>(2048),ans=alloc<Stat>(1);
 constexpr int block=128;int grid=N*N*5*((N+block-1)/block);
 init<<<grid,block>>>(q,p,v,b,qq,vv,pr,N,R,1,amp,lin,bc,seed,atof(argv[13]),atof(argv[14]));
 CK(cudaGetLastError());CK(cudaMemset(pp,0,n*sizeof(T)));CK(cudaDeviceSynchronize());
 auto start=chrono::steady_clock::now();
 time_t begin=time(nullptr);
 int limit=argc>12?atoi(argv[12]):0;
 for(int k=0;k<=lround(Tmax/dt);k++){
  bool sample=k%lround(period/dt)==0;
  T coeff=atof(argv[15]);
  project<<<nb,128>>>(q,v,N,coeff,D);
  applyM<<<grid,block>>>(D,MD,N);
  applyM<<<grid,block>>>(v,vv,N);
  #define UPDATE(B) advance<B><<<nb,128>>>(q,p,v,qq,pp,vv,b,e,N,N/2-16,width,damp,dt,k==0,bc,coeff,D,MD,gain)
  if(sample){UPDATE(true);}else{UPDATE(false);}
  if(sample){
   CK(cudaGetLastError());
   measure<<<nb,128>>>(q,p,pp,e,b,pr,buf,N,R,k==0,lin,0,0.,0.);reduce<<<2048,64>>>(buf,nb,tmp);reduce<<<1,64>>>(tmp,2048,ans);
   Stat h;CK(cudaMemcpy(&h,ans,sizeof(Stat),cudaMemcpyDeviceToHost));CK(cudaDeviceSynchronize());
   double center=h.u[62]/h.u[10];if(!isfinite(center))return 6;
   int side=4*R+3,n2=(side*side*side+127)/128;
   if(n2>nb)return 5;
   measure<<<n2,128>>>(q,p,pp,e,b,pr,buf,N,R,k==0,lin,side,center,atof(argv[13]));
   reduce<<<2048,64>>>(buf,n2,tmp);reduce<<<1,64>>>(tmp,2048,ans);
   Stat extra;CK(cudaMemcpy(&extra,ans,sizeof(Stat),cudaMemcpyDeviceToHost));CK(cudaDeviceSynchronize());
   printf("%.10g",k*dt);for(double x:h.u){printf(" %.14g",x);if(!isfinite(x))return 3;}for(int l=0;l<17;l++)printf(" %.14g",extra.u[l]);printf("\n");fflush(stdout);
   if(limit&&time(nullptr)>begin+limit)return 4;
  }
  swap(p,pp);swap(q,qq);swap(v,vv);
 }
 fprintf(stderr,"%d R%d dt%g end%g %g seconds\n",N,R,double(dt),double(Tmax),chrono::duration<double>(chrono::steady_clock::now()-start).count());
}
