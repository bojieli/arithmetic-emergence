#include <cuda_runtime.h>
#include <cufft.h>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include "params.h"
#define CK(x) do{if((x)!=0){fprintf(stderr,"line %d error\n",__LINE__);exit(2);}}while(0)
using cd=double2;
constexpr double k0=.20890894205034952,filterden=12*(1+k0),twopi=6.283185307179586476925286766559;
struct Setup:Run{
 int count;
 double f0,f1,h,K,H,scale,scale2,a,b,aa,ab,bb,ha,hb;
 void init(){
    count=N*N;h=.2/n;K=k0/(n*n);H=1+k0-K;
    scale2=0.;scale=0.;for(int j=-J;j<=J;j++){double t=twopi*s*j/N;scale+=exp(-.5*t*t);t=twopi*width*j/N;scale2+=exp(-.5*t*t);}
    f0=on*(.2*log(84.79318771573914)-.8);f1=-f0/(1+.04*f0);
    a=2/(2+.04*f0);b=2-a;
    double c=1/(a*a),d=1/(a*b),l=1/(b*b),A=c+2*d+l,u=.5*c,v=u+d;
    aa=A/3-.5*(2*d+l);bb=A/3-.5*l;ab=2*A/3-(2*d+l);
    ha=A*A/6-u*(A-u);hb=A*A/6-v*(A-v);
 }
};
struct Mat{double a,b,c,d;};
__device__ double sq(double x){return x*x;}
__device__ Mat freeop(Setup r,int x,int y){
 double X=twopi*x/r.N,Y=twopi*y/r.N;
 double l=4*(r.K*(sq(sin(.5*X))+sq(sin(.5*Y)))+r.H*(sq(sin(2.5*X))+sq(sin(2.5*Y))));
 double a=1.,b=0.,c=0.,d=1.;
 for(int t=0;t<4;t++){
    double u=2+.04*((t==0||t==3?r.f0:r.f1)-l);
    double e=u*a-c,g=u*b-d;c=a;d=b;a=e;b=g;
 }
 return {a,b,c,d};
}
__global__ void launch(Setup r,cd *out,int signA,int signB){
 int i=threadIdx.x+blockIdx.x*blockDim.x;
 if(i>=r.count)return;
 int x=i%r.N,y=i/r.N;
 if(x>r.N/2)x-=r.N;if(y>r.N/2)y-=r.N;
 cd X={},P={};
 for(int z=0;z<2;z++){
   int center=z?-2*r.k:r.k;
   for(int sg=-1;sg<=1;sg+=2){
      int j=sg*x-center,k=sg*y-center;
      if(abs(j)>r.J||abs(k)>r.J)continue;
      double step=twopi/r.N;
      double phase=(z?r.phi:0.)-step*(j*(z?r.bx:r.ax)+k*(z?r.by:r.ay));
      double mult=(z?signB:signA)*r.eps*exp(-.5*(sq(step*r.s*j)+sq(step*r.width*k)))/(r.scale*r.scale2);
      double a=mult*cos(phase),b=mult*sin(phase);
      Mat m=freeop(r,x,y);
      double co=.5*(m.a+m.d),re=(co-m.a)/m.b,im=-sqrt(1-co*co)/m.b;
      X.x+=a;X.y+=sg*b;P.x+=a*re-b*im;P.y+=sg*(b*re+a*im);
   }
 }
 out[i]=X;out[i+r.count]=P;
}

#include "dual.cuh"
__global__ void realstate(Setup r,cd*y,Jet*x,Jet*p,int part){
 int i=threadIdx.x+blockIdx.x*blockDim.x;
 if(i>=r.count)return;
 int X=i%r.N-r.N/2,Y=i/r.N-r.N/2;
 double dx=(X==-r.N/2?0:X),dy=(Y==-r.N/2?0:Y);
 double odd=dx*dy*(X*X-Y*Y)/sq(104.*104.);
 double v=r.bg*exp(-.5*(X*X+Y*Y)/(104.*104.))*(1+2*r.shift*odd);
 if(part==0){x[i]=Jet(v,y[i].x);p[i]=Jet(v,y[i+r.count].x);}
 else{x[i].y=y[i].x;p[i].y=y[i+r.count].x;}
}
__device__ int nb(Setup r,int i,int x,int y,int j,int d){
 int t=(d<2?x:y)+(d%2?j:-j);
 if(t<0)t+=r.N;if(t>=r.N)t-=r.N;
 return d<2?i+t-x:i+(t-y)*r.N;
}
__device__ Jet L(Setup r,const Jet*x,int i){
 int X=i%r.N,Y=i/r.N;Jet l=0.;
 #pragma unroll
 for(int d=0;d<4;d++){
    l+=r.K*(x[i]-x[nb(r,i,X,Y,1,d)])+r.H*(x[i]-x[nb(r,i,X,Y,5,d)]);
 }
 return l;
}
__global__ void smooth(Setup r,const Jet *x,Jet *s,Jet *b){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   if(i>=r.count)return;
   Jet v=x[i]-L(r,x,i)/filterden;
   s[i]=v;b[i]=v*invroot(1+v*v);
}
__global__ void grad(Setup r,const Jet *s,const Jet *b,Jet *F){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   if(i>=r.count)return;
   int X=i%r.N,Y=i/r.N;
   Jet v=s[i],z=b[i],M=0.,B=0.;
   #pragma unroll
   for(int a=0;a<2;a++){
      int j=a?(r.blend?4:5):1;
      double w=r.blend?(a?.2:.8)*r.K:(a?r.H:r.K);
      #pragma unroll
      for(int t=0;t<4;t++){
         int k=nb(r,i,X,Y,j,t);
         Jet e=v-s[k];M+=.5*w*e*e;B+=w*(z+b[k])*e;
      }
   }
   Jet f=invroot(1+v*v), y=v/r.n;
   F[i]=r.gamma*(M*f*f*f+B)-v*y*y*y*y;
}
__global__ void evolve(Setup r,double f,const Jet *x,Jet *p,const Jet *F){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   if(i>=r.count)return;
   p[i]=2*x[i]-p[i]+.04*(f*x[i]-L(r,x,i)+F[i]-L(r,F,i)/filterden);
}
__global__ void pack(Setup r,cd *y,const Jet *x,const Jet *p,Jet *q,Jet*s,Jet*t){
 int i=threadIdx.x+blockIdx.x*blockDim.x;
 if(i>=r.count)return;
 Jet a=x[i],b=p[i];
 #pragma unroll
 for(int k=0;k<6;k++){y[i+2*k*r.count]={a.get(k),0.};y[i+(2*k+1)*r.count]={b.get(k),0.};}
 q[i]=(x[i]+p[i])/(2*r.a);
 Jet X=x[i]-L(r,x,i)/filterden,P=p[i]-L(r,p,i)/filterden;
 s[i]=(X+P)/(2*r.a);t[i]=r.a*(X-P)/r.h;
}
__device__ Jet sat(Jet v){return v*invroot(1+v*v);}
__global__ void shadow(Setup r,const Jet*s,const Jet*t,Jet*F,Jet*G,Jet*pot,Jet*hess){
 int i=threadIdx.x+blockIdx.x*blockDim.x;
 if(i>=r.count)return;
 int X=i%r.N,Y=i/r.N;
 Jet M=0.,U=0.,P=0.,A=0.,B=0.,S=s[i],T=t[i];double a=r.a,b=r.b;
 #pragma unroll
 for(int j=0;j<2;j++){
   int u=j?(r.blend?4:5):1;
   double w=r.blend?(j?.2:.8)*r.K:(j?r.H:r.K);
   #pragma unroll
   for(int d=0;d<4;d++){
      int k=nb(r,i,X,Y,u,d);
      Jet v=S-s[k],l=T-t[k];
      M+=.5*w*v*v;U+=.5*w*v*l;P+=.5*w*l*l;
      A+=w*(sat(a*S)+sat(a*s[k]))*v;B+=w*(sat(b*S)+sat(b*s[k]))*v;
   }
 }
 Jet H=0.,V=0.;double n2=r.n*r.n;
 for(int j=0;j<2;j++){
   double e=j?b:a;Jet z=e*S,u=invroot(1+z*z),d=u*u*u,d2=-3*z*u*u*d;
   Jet h=-r.gamma*n2*e*e*(sq(e*T)*d2*M+4*e*d*T*U+2*z*u*P)+5*e*e*sq(sq(z))*T*T/n2;
   H+=(j?r.hb:r.ha)*h;
   V+=.5*(-r.gamma*n2*z*u*e*e*M+sq(z)*sq(sq(z))/(6*n2));
   (j?G:F)[i]=r.gamma*(d*e*e*M+e*(j?B:A))-z*sq(sq(z))/sq(n2);
 }
 pot[i]=V;hess[i]=H;
}
struct Out{double q,u,v,z;};
__global__ void score(Setup r,const cd *y,const Jet*q,const Jet*F,const Jet*G,const Jet*pot,const Jet*hess,Out *out){
 int i=threadIdx.x+blockIdx.x*blockDim.x;
 if(i>=r.count)return;
 Jet X,Y,P,Q;
 #pragma unroll
 for(int k=0;k<6;k++){
  cd u=y[i+2*k*r.count],v=y[i+(2*k+1)*r.count];
  X.get(k)=u.x;Y.get(k)=u.y;P.get(k)=v.x;Q.get(k)=v.y;
 }
 Mat m=freeop(r,i%r.N,i/r.N);
 double co=.5*(m.a+m.d),sn2=(1-co)*(1+co),h=r.h;
 double ratio=i?acos(co)/sqrt(sn2):1.;
 double slope=i?(m.d-m.a)/(2*m.b):1.;
 Jet value=sq(P-slope*X)+sq(Q-slope*Y);
 if(i)value+=sn2/sq(m.b)*(sq(X)+sq(Y));
 value=value*(-m.b)*ratio/(8*h*h*r.count*r.count);
 double n2=r.n*r.n;Jet l=n2*L(r,q,i);
 Jet a=l*r.a*r.a,b=l*r.b*r.b;
 Jet c=-n2*r.a*(F[i]-L(r,F,i)/filterden),d=-n2*r.b*(G[i]-L(r,G,i)/filterden);
 Jet W=r.aa*c*(2*a+c)+r.bb*d*(2*b+d)+r.ab*(a*d+b*c+c*d);
 __shared__ Out vals[128];
 int t=threadIdx.x;
 vals[t]={value.w,pot[i].w/r.count,.25*h*h*(W.w+hess[i].w)/r.count,value.a};__syncthreads();
 for(int j=64;j>0;j/=2){
   if(t<j){Out z=vals[t+j];vals[t].q+=z.q;vals[t].u+=z.u;vals[t].v+=z.v;vals[t].z+=z.z;}
   __syncthreads();
 }
 if(!t)out[blockIdx.x]=vals[0];
}
void run(Setup r){
 r.init();r.eps=1.;int N=r.count,G=N/128;
 if(N%128)exit(3);
 Jet *x,*p,*s,*t,*F,*H,*q,*pot,*hess;cd *y;Out *out;
 for(auto a:{&x,&p,&s,&t,&F,&H,&q,&pot,&hess}){CK(cudaMalloc(a,N*sizeof(Jet)));}
 CK(cudaMalloc(&y,12*N*sizeof(cd)));CK(cudaMalloc(&out,G*sizeof(Out)));
 int sizes[]={r.N,r.N};
 cufftHandle plan;CK(cufftPlanMany(&plan,2,sizes,nullptr,1,N,nullptr,1,N,CUFFT_Z2Z,2));
 cufftHandle fft;CK(cufftPlanMany(&fft,2,sizes,nullptr,1,N,nullptr,1,N,CUFFT_Z2Z,12));
 std::vector<Out> vals(G);
 {
   for(int part=0;part<2;part++){
   launch<<<G,128>>>(r,y,1-part,part);
   CK(cufftExecZ2Z(plan,y,y,CUFFT_INVERSE));
   realstate<<<G,128>>>(r,y,x,p,part);
   }
   for(int j=0;j<=512;j++){
      if(j%64==0){
        pack<<<G,128>>>(r,y,x,p,q,s,t);
        CK(cufftExecZ2Z(fft,y,y,CUFFT_FORWARD));
        shadow<<<G,128>>>(r,s,t,F,H,pot,hess);
        score<<<G,128>>>(r,y,q,F,H,pot,hess,out);
        CK(cudaMemcpy(vals.data(),out,G*sizeof(Out),cudaMemcpyDeviceToHost));
        long double Q=0,U=0,V=0,Z=0;
        for(auto v:vals){Q+=v.q;U+=v.u;V+=v.v;Z+=v.z;}
        if(!std::isfinite(Q+U+V+Z))exit(4);
        printf("%d %d %.20Lg %.20Lg %.20Lg %.20Lg",r.i,j/4,Q,U,V,Z);
        auto record=[&](int dx,int dy){
           double value;
           CK(cudaMemcpy(&value,&x[(r.N/2+dy)*r.N+r.N/2+dx].a,sizeof(double),cudaMemcpyDeviceToHost));
           printf(" %.17g",value);
        };
        record(0,0);
        for(int d:{1,5,37,104,256,511})for(int sig:{-1,1}){
           record(sig*d,0);record(0,sig*d);record(sig*d,sig*d);record(sig*d,-sig*d);
        }
        record(45,99);printf("\n");
      }
      if(j==512)break;
      smooth<<<G,128>>>(r,x,s,t);grad<<<G,128>>>(r,s,t,F);
      evolve<<<G,128>>>(r,(j%4==0||j%4==3)?r.f0:r.f1,x,p,F);
      std::swap(p,x);
   }
   fflush(stdout);
 }
 CK(cufftDestroy(fft));CK(cufftDestroy(plan));CK(cudaFree(y));CK(cudaFree(out));
 for(auto a:{x,p,s,t,F,H,q,pot,hess}){CK(cudaFree(a));}
}
int main(){Setup r;while(r.read())run(r);}
