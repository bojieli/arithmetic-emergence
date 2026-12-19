#include <cuda_runtime.h>
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
#define OK(x) do{auto err=(x);if(err){fprintf(stderr,"%s\n",cudaGetErrorString(err));exit(1);}}while(0)
#ifndef F
#define F 2
#endif
constexpr double dt=.2/F,scale=1./(F*F),D=1.01*F*F-.01;
constexpr double pi=3.14159265358979323846;
__constant__ double C[5],S[5];
__global__ void evolve(int N,double* p,const double* q,int flat){
 int i=blockIdx.x*256+threadIdx.x,L=N*625;
 if(i>=3*L)return;
 int w=i/625%N,x=i/125%5,y=i/5%25,z=i%5,g=flat?0:x;
 int base=i-i%625;
 double t=q[i];
 double small=q[base+((x+1)%5*25+y)*5+z]+q[base+((x+4)%5*25+y)*5+z]
 +q[base+(x*25+(y+1)%25)*5+(z+g)%5]+q[base+(x*25+(y+24)%25)*5+(z+5-g)%5]+q[i+625-(w==N-1?L:0)]+q[i-625+(w==0?L:0)];
 double big=q[base+(x*25+(y+5)%25)*5+z]+q[base+(x*25+(y+20)%25)*5+z]+D*(q[i+3125-(w>=N-5?L:0)]+q[i-3125+(w<5?L:0)]);
 p[i]=2*t-p[i]+scale*(-(.18+.08*D)*t+.01*small+.04*big+.004*t*log(fmax(t*t,1e-100)));
}
__global__ void inject(int N,double*q,int t,const double* shape){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=3*N*625)return;
 int w=i/625%N,k=i/(N*625),x=i/125%5,y=i/5%25,z=i%5;
 int a=k,b=1;
 q[i]+= shape[w]*(t==0?C[(z+125-b*y)%5]:cos(2*pi*((a*x*5+y)%25)/25));
}
__global__ void sample(int N,const double*q,double2*out){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=3*N)return;
 int w=i%N,a=i/N,b=1,L=N*625;
 double re=0,im=0;
 for(int j=0;j<5;j++){
  double v=0;
  for(int x=0;x<5;x++)for(int z=0;z<5;z++){
   int l=w*625+x*125+j*25+z;
   v+=C[z]*q[a*L+l];
  }
  re+=C[j]*v*.2;im-=S[j]*v*.2;
 }
 out[i]=make_double2(re,im);
}
double f(double x){return x*(.1*log(max(1e-100,x*x))-1.1);}
double osc(double t){
 int n=int(abs(t)*256)+1;
 double x=1,v=0,h=t/n;
 while(n--){double a=f(x),b=f(x+h*v/2),c=f(x+h*v/2+h*h*a/4),d=f(x+h*v+h*h*b/2);
 x+=h*v+h*h*(a+b+c)/6;v+=h*(a+2*b+2*c+d)/6;}
 return x;
}
__global__ void meanfield(int N,const double* q,double* out,double center){
 int k=blockIdx.x,j=threadIdx.x;
 __shared__ double v[256];double h=0;
 int i=(int)floor(5*F*center);double a=5*F*center-i;
 for(int z=j;z<625;z+=256){
  h+=(1-a)*q[(k*N+(i+N)%N)*625+z]+a*q[(k*N+(i+N+1)%N)*625+z];
 }
 v[j]=h;__syncthreads();
 for(int l=128;l;l/=2){if(j<l)v[j]+=v[j+l];__syncthreads();}
 if(!j)out[k]=v[0]/625;
}
int main(int argc,char**argv){
 int N=F*atoi(argv[1]),L=N*625,K=3*L;
 double c[5],s[5];for(int i=0;i<5;i++){c[i]=cos(2*pi*i/5);s[i]=sin(2*pi*i/5);}
 OK(cudaMemcpyToSymbol(C,c,sizeof(c)));OK(cudaMemcpyToSymbol(S,s,sizeof(s)));
 vector<double> u(N),p(N),q(N);double v=atof(argv[2]),g=1/sqrt(1-v*v/1.01);
 for(int i=0;i<N;i++)for(int j=0;j<2;j++){double w=dt*remainder(i,N),t=-dt*j;
 (j?p:u)[i]=-osc(g*(t-v*w/1.01))*exp(-.05*pow(g*(w-v*t),2)/1.01);}
 vector<double> P,U,center;double* profile;OK(cudaMalloc(&profile,4*N*8));
 for(int t=-atoi(argv[4])*F;t<=602*F;t++){
  if(!t){P=p;U=u;}
  if(t==0||t==2*F){
   int offset=t==0?0:2*N;
   int kind=atoi(argv[3]);
   vector<double>A(N),B(N);
   double re0=0,im0=0;
   for(int i=0;i<N;i++){
    double a=u[i],b=u[(i+1)%N],d=u[(i+5)%N];
    double U=2*a-p[i]+scale*(-(.06+.08*D)*a+.01*(b+u[(i+N-1)%N])+.04*D*(d+u[(i+N-5)%N])+.004*a*log(max(a*a,1e-100)));
    double e=pow((U-p[i])/(2*dt),2)+.25*pow(b-a,2)+D*pow(d-a,2)+a*a*(1.1-.1*log(max(1e-100,a*a)));
    re0+=cos(2*pi*i/N)*e;im0+=sin(2*pi*i/N)*e;
   }
   double w0=dt*N*atan2(im0,re0)/(2*pi);
   for(int i=0;i<N;i++){
    auto pulse=[&](double c){double x=remainder(dt*i-c,N*dt);return abs(x)<=4?exp(-.05*x*x):0.;};
    if(kind==1){A[i]=.05*dt*u[i];B[i]=0;}
    else if(kind==2){A[i]=.04*pulse(w0);B[i]=.04*pulse(w0-v*dt);}
    else if((kind==3)==(t==0)){A[i]=.04*u[i];B[i]=.04*p[i];}
    else{A[i]=atoi(argv[5])*.05*dt*pulse(t==0?w0:center[0]);B[i]=0;}
   }
   OK(cudaMemcpy(profile+offset,A.data(),N*8,cudaMemcpyHostToDevice));
   OK(cudaMemcpy(profile+offset+N,B.data(),N*8,cudaMemcpyHostToDevice));
  }
  double re=0,im=0;
  for(int i=0;i<N;i++){
   double a=u[i],b=u[(i+1)%N],d=u[(i+5)%N];
   q[i]=2*a-p[i]+scale*(-(.06+.08*D)*a+.01*(b+u[(i+N-1)%N])+.04*D*(d+u[(i+N-5)%N])+.004*a*log(max(a*a,1e-100)));
   double e=pow((q[i]-p[i])/(2*dt),2)+.25*pow(b-a,2)+D*pow(d-a,2)+a*a*(1.1-.1*log(max(1e-100,a*a)));
   re+=cos(2*pi*i/N)*e;im+=sin(2*pi*i/N)*e;
  }
  if(t>=0)center.push_back(dt*N*atan2(im,re)/(2*pi));p.swap(u);u.swap(q);
 }
 double arg=center[0]/dt;int left=floor(arg);double frac=arg-left;
 auto field=[&](const vector<double>&U){return U[(left+N)%N]*(1-frac)+U[(left+N+1)%N]*frac;};
 printf("phase %d %.3f %.17g %.17g\n",atoi(argv[4]),v,field(U),(field(U)-field(P))/dt);
 double *d1,*d2;double2*result;OK(cudaMalloc(&d1,K*8));OK(cudaMalloc(&d2,K*8));OK(cudaMalloc(&result,16*3*N));
 vector<double> val(K);vector<double2> out(N*3);
 double *read;OK(cudaMalloc(&read,25*8));double obs[25];
 for(int mode:{0,1,5}){
  for(int j=0;j<2;j++){
   for(int i=0;i<K;i++)val[i]=mode==1?0:(j?P:U)[i/625%N];
   OK(cudaMemcpy(j?d2:d1,val.data(),K*8,cudaMemcpyHostToDevice));
  }
  for(int t=0;t<=602*F;t++){
   if(mode!=5&&(t==0||t==2*F)){
    int offset=t==0?0:2*N;
    inject<<<(K+255)/256,256>>>(N,d1,t,profile+offset);
    inject<<<(K+255)/256,256>>>(N,d2,t,profile+offset+N);
   }
   if(t>=3*F&&t%F==0){
    meanfield<<<3,256>>>(N,d1,read,center[t]);
    OK(cudaMemcpy(obs,read,25*8,cudaMemcpyDeviceToHost));
    sample<<<(3*N+255)/256,256>>>(N,d1,result);
    OK(cudaMemcpy(out.data(),result,16*N*3,cudaMemcpyDeviceToHost));
    for(int k=0;k<3;k++){
     double re=0,im=0,all=0,m[3]={};
     for(int i=0;i<N;i++){
      auto h=out[k*N+i];double r=h.x*h.x+h.y*h.y;all+=r;
      for(int a=0;a<3;a++)if(abs(remainder(dt*i-((1-a)*center[t]+a*center[0]),dt*N))<=5){
       m[a]+=r;if(!a){re+=h.x*h.x-h.y*h.y;im+=2*h.x*h.y;}
      }
     }
     printf("%.3f %.17g ",v,obs[k]);printf("%d %d %d %d %d %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g\n",N,mode,t/F-2,k,1,center[0],center[t],re,im,all,m[0],m[1],m[2]);
    }
    fflush(stdout);
   }
   if(t<602*F){evolve<<<(K+255)/256,256>>>(N,d2,d1,mode==2);swap(d1,d2);}
  }
 }
}
