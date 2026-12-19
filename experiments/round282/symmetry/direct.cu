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
__global__ void realstate(Setup r,cd*y,double*x,double*p){
 int i=threadIdx.x+blockIdx.x*blockDim.x;
 if(i>=r.count)return;
 int X=i%r.N-r.N/2,Y=i/r.N-r.N/2;
 double dx=(X==-r.N/2?0:X),dy=(Y==-r.N/2?0:Y);
 double odd=dx*dy*(X*X-Y*Y)/sq(104.*104.);
 double v=r.bg*exp(-.5*(X*X+Y*Y)/(104.*104.))*(1+2*r.shift*odd);
 x[i]=y[i].x+v;p[i]=y[i+r.count].x+v;
}
__device__ int nb(Setup r,int i,int x,int y,int j,int d){
 int t=(d<2?x:y)+(d%2?j:-j);
 if(t<0)t+=r.N;if(t>=r.N)t-=r.N;
 return d<2?i+t-x:i+(t-y)*r.N;
}
__device__ double L(Setup r,const double*x,int i){
 int X=i%r.N,Y=i/r.N;double l=0.;
 #pragma unroll
 for(int d=0;d<4;d++){
    l+=r.K*(x[i]-x[nb(r,i,X,Y,1,d)])+r.H*(x[i]-x[nb(r,i,X,Y,5,d)]);
 }
 return l;
}
__global__ void smooth(Setup r,const double *x,double *s,double *b){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   if(i>=r.count)return;
   double v=x[i]-L(r,x,i)/filterden;
   s[i]=v;b[i]=v/sqrt(1+v*v);
}
__global__ void grad(Setup r,const double *s,const double *b,double *F){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   if(i>=r.count)return;
   int X=i%r.N,Y=i/r.N;
   double v=s[i],z=b[i],M=0.,B=0.;
   #pragma unroll
   for(int a=0;a<2;a++){
      int j=a?(r.blend?4:5):1;
      double w=r.blend?(a?.2:.8)*r.K:(a?r.H:r.K);
      #pragma unroll
      for(int t=0;t<4;t++){
         int k=nb(r,i,X,Y,j,t);
         double e=v-s[k];M+=.5*w*e*e;B+=w*(z+b[k])*e;
      }
   }
   double f=1/sqrt(1+v*v), y=v/r.n;
   F[i]=r.gamma*(M*f*f*f+B)-v*y*y*y*y;
}
__global__ void evolve(Setup r,double f,const double *x,double *p,const double *F){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   if(i>=r.count)return;
   p[i]=2*x[i]-p[i]+.04*(f*x[i]-L(r,x,i)+F[i]-L(r,F,i)/filterden);
}
__global__ void pack(Setup r,cd *y,const double *x,const double *p,double *q,double*s,double*t){
 int i=threadIdx.x+blockIdx.x*blockDim.x;
 if(i>=r.count)return;
 y[i]={x[i],0.};y[i+r.count]={p[i],0.};
 q[i]=(x[i]+p[i])/(2*r.a);
 double X=x[i]-L(r,x,i)/filterden,P=p[i]-L(r,p,i)/filterden;
 s[i]=(X+P)/(2*r.a);t[i]=r.a*(X-P)/r.h;
}
__device__ double sat(double v){return v/sqrt(1+v*v);}
__global__ void shadow(Setup r,const double*s,const double*t,double*F,double*G,double*pot,double*hess){
 int i=threadIdx.x+blockIdx.x*blockDim.x;
 if(i>=r.count)return;
 int X=i%r.N,Y=i/r.N;
 double M=0.,U=0.,P=0.,A=0.,B=0.,S=s[i],T=t[i],a=r.a,b=r.b;
 #pragma unroll
 for(int j=0;j<2;j++){
   int u=j?(r.blend?4:5):1;
   double w=r.blend?(j?.2:.8)*r.K:(j?r.H:r.K);
   #pragma unroll
   for(int d=0;d<4;d++){
      int k=nb(r,i,X,Y,u,d);
      double v=S-s[k],l=T-t[k];
      M+=.5*w*v*v;U+=.5*w*v*l;P+=.5*w*l*l;
      A+=w*(sat(a*S)+sat(a*s[k]))*v;B+=w*(sat(b*S)+sat(b*s[k]))*v;
   }
 }
 double H=0.,V=0.,n2=r.n*r.n;
 for(int j=0;j<2;j++){
   double e=j?b:a,z=e*S,u=1/sqrt(1+z*z),d=u*u*u,d2=-3*z*u*u*d;
   double h=-r.gamma*n2*e*e*(sq(e*T)*d2*M+4*e*d*T*U+2*z*u*P)+5*e*e*sq(sq(z))*T*T/n2;
   H+=(j?r.hb:r.ha)*h;
   V+=.5*(-r.gamma*n2*z*u*e*e*M+sq(z)*sq(sq(z))/(6*n2));
   (j?G:F)[i]=r.gamma*(d*e*e*M+e*(j?B:A))-z*sq(sq(z))/sq(n2);
 }
 pot[i]=V;hess[i]=H;
}
struct Out{double q,u,v,z;};
__global__ void score(Setup r,const cd *y,const double*q,const double*F,const double*G,const double*pot,const double*hess,Out *out){
 int i=threadIdx.x+blockIdx.x*blockDim.x;
 if(i>=r.count)return;
 cd X=y[i],P=y[i+r.count];Mat m=freeop(r,i%r.N,i/r.N);
 double co=.5*(m.a+m.d),sn2=(1-co)*(1+co),h=r.h;
 double ratio=i?acos(co)/sqrt(sn2):1.;
 double slope=i?(m.d-m.a)/(2*m.b):1.;
 double value=sq(P.x-slope*X.x)+sq(P.y-slope*X.y);
 if(i)value+=sn2/sq(m.b)*(sq(X.x)+sq(X.y));
 value*=(-m.b)*ratio/(8*h*h*r.count*r.count);
 double n2=r.n*r.n,l=n2*L(r,q,i);
 double a=l*r.a*r.a,b=l*r.b*r.b;
 double c=-n2*r.a*(F[i]-L(r,F,i)/filterden),d=-n2*r.b*(G[i]-L(r,G,i)/filterden);
 double W=r.aa*c*(2*a+c)+r.bb*d*(2*b+d)+r.ab*(a*d+b*c+c*d);
 __shared__ Out vals[128];
 int t=threadIdx.x;
 vals[t]={value,pot[i]/r.count,.25*h*h*(W+hess[i])/r.count,i?0.:value};__syncthreads();
 for(int j=64;j>0;j/=2){
   if(t<j){Out z=vals[t+j];vals[t].q+=z.q;vals[t].u+=z.u;vals[t].v+=z.v;vals[t].z+=z.z;}
   __syncthreads();
 }
 if(!t)out[blockIdx.x]=vals[0];
}
void run(Setup r){
 r.init();int N=r.count,G=N/128;
 if(N%128)exit(3);
 double *x,*p,*s,*t,*F,*H,*q,*pot,*hess;cd *y;Out *out;
 for(auto a:{&x,&p,&s,&t,&F,&H,&q,&pot,&hess}){CK(cudaMalloc(a,N*sizeof(double)));}
 CK(cudaMalloc(&y,2*N*sizeof(cd)));CK(cudaMalloc(&out,G*sizeof(Out)));
 int sizes[]={r.N,r.N};
 cufftHandle plan;CK(cufftPlanMany(&plan,2,sizes,nullptr,1,N,nullptr,1,N,CUFFT_Z2Z,2));
 std::vector<Out> vals(G);
 for(int a:{1,-1,0})for(int b:{1,-1}){
   launch<<<G,128>>>(r,y,a,b);
   CK(cufftExecZ2Z(plan,y,y,CUFFT_INVERSE));
   realstate<<<G,128>>>(r,y,x,p);
   for(int j=0;j<=512;j++){
      if(j%64==0){
        pack<<<G,128>>>(r,y,x,p,q,s,t);
        CK(cufftExecZ2Z(plan,y,y,CUFFT_FORWARD));
        shadow<<<G,128>>>(r,s,t,F,H,pot,hess);
        score<<<G,128>>>(r,y,q,F,H,pot,hess,out);
        CK(cudaMemcpy(vals.data(),out,G*sizeof(Out),cudaMemcpyDeviceToHost));
        long double Q=0,U=0,V=0,Z=0;
        for(auto v:vals){Q+=v.q;U+=v.u;V+=v.v;Z+=v.z;}
        if(!std::isfinite(Q+U+V+Z))exit(4);
        printf("%d %d %d %d %.20Lg %.20Lg %.20Lg %.20Lg\n",r.i,a,b,j/4,Q,U,V,Z);
      }
      if(j==512)break;
      smooth<<<G,128>>>(r,x,s,t);grad<<<G,128>>>(r,s,t,F);
      evolve<<<G,128>>>(r,(j%4==0||j%4==3)?r.f0:r.f1,x,p,F);
      std::swap(p,x);
   }
   fflush(stdout);
 }
 CK(cufftDestroy(plan));CK(cudaFree(y));CK(cudaFree(out));
 for(auto a:{x,p,s,t,F,H,q,pot,hess}){CK(cudaFree(a));}
}
int main(){Setup r;while(r.read())run(r);}
